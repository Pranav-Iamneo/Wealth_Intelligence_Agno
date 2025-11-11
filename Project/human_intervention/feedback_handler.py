"""
Feedback Handler - Collects and processes client feedback on wealth recommendations.
Enables continuous improvement through client input and satisfaction tracking.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
from utils.logger import setup_logger
from utils.database import execute_query, execute_insert, execute_update

logger = setup_logger(__name__)


class FeedbackHandler:
    """
    Manages client feedback collection and processing for wealth recommendations.
    Tracks satisfaction, implementation outcomes, and continuous improvement.
    """

    def __init__(self):
        """Initialize the feedback handler."""
        logger.info("Feedback Handler initialized")
        self._initialize_feedback_tables()

    def _initialize_feedback_tables(self):
        """Create feedback tracking tables if they don't exist."""
        from utils.database import get_db_connection, close_db_connection

        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Client feedback table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS client_feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER NOT NULL,
                    recommendation_id INTEGER,
                    feedback_type TEXT NOT NULL,
                    rating INTEGER,
                    content TEXT,
                    sentiment TEXT,
                    status TEXT DEFAULT 'received',
                    submitted_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    responded_date TIMESTAMP,
                    FOREIGN KEY (client_id) REFERENCES clients(id)
                )
            """)

            # Implementation tracking table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS recommendation_implementation (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER NOT NULL,
                    recommendation_id INTEGER,
                    recommendation_type TEXT NOT NULL,
                    implementation_status TEXT DEFAULT 'not_started',
                    started_date DATE,
                    completed_date DATE,
                    outcome_notes TEXT,
                    actual_impact REAL,
                    lessons_learned TEXT,
                    FOREIGN KEY (client_id) REFERENCES clients(id)
                )
            """)

            conn.commit()
            logger.debug("Feedback tables initialized")

        except Exception as e:
            logger.error(f"Error initializing feedback tables: {e}")
            if conn:
                conn.rollback()
        finally:
            if conn:
                close_db_connection(conn)

    def submit_feedback(
        self,
        client_id: int,
        feedback_type: str,
        content: str,
        recommendation_id: int = None,
        rating: int = None
    ) -> Optional[int]:
        """
        Submit client feedback on a wealth recommendation or service.

        Args:
            client_id: Client ID
            feedback_type: Type (general, recommendation, service, complaint)
            content: Feedback content
            recommendation_id: Related recommendation ID (optional)
            rating: Rating 1-5 (optional)

        Returns:
            Feedback ID if successful, None otherwise
        """
        logger.info(f"Submitting feedback from client {client_id}, type: {feedback_type}")

        # Validate rating if provided
        if rating is not None and (rating < 1 or rating > 5):
            logger.error("Invalid rating: must be between 1 and 5")
            return None

        # Determine sentiment based on rating
        sentiment = None
        if rating:
            if rating >= 4:
                sentiment = 'positive'
            elif rating == 3:
                sentiment = 'neutral'
            else:
                sentiment = 'negative'

        query = """
            INSERT INTO client_feedback
            (client_id, recommendation_id, feedback_type, rating, content, sentiment)
            VALUES (?, ?, ?, ?, ?, ?)
        """

        params = (client_id, recommendation_id, feedback_type, rating, content, sentiment)

        try:
            feedback_id = execute_insert(query, params)
            if feedback_id:
                logger.info(f"Feedback submitted successfully: ID {feedback_id}")
            return feedback_id
        except Exception as e:
            logger.error(f"Error submitting feedback: {e}")
            return None

    def request_clarification(
        self,
        client_id: int,
        recommendation_id: int,
        question: str
    ) -> Optional[int]:
        """
        Request clarification on a wealth recommendation.

        Args:
            client_id: Client ID
            recommendation_id: Recommendation needing clarification
            question: Clarification question

        Returns:
            Feedback ID if successful, None otherwise
        """
        logger.info(f"Client {client_id} requesting clarification on recommendation {recommendation_id}")

        return self.submit_feedback(
            client_id=client_id,
            feedback_type='clarification_request',
            content=question,
            recommendation_id=recommendation_id
        )

    def rate_recommendation(
        self,
        client_id: int,
        recommendation_id: int,
        rating: int,
        comment: str = None
    ) -> Optional[int]:
        """
        Rate a wealth recommendation (1-5 scale).

        Args:
            client_id: Client ID
            recommendation_id: Recommendation being rated
            rating: Rating from 1 (poor) to 5 (excellent)
            comment: Optional comment

        Returns:
            Feedback ID if successful, None otherwise
        """
        logger.info(f"Client {client_id} rating recommendation {recommendation_id}: {rating}/5")

        if rating < 1 or rating > 5:
            logger.error("Invalid rating: must be between 1 and 5")
            return None

        return self.submit_feedback(
            client_id=client_id,
            feedback_type='rating',
            content=comment or f"Rating: {rating}/5",
            recommendation_id=recommendation_id,
            rating=rating
        )

    def mark_recommendation_implemented(
        self,
        client_id: int,
        recommendation_id: int,
        recommendation_type: str,
        outcome_notes: str = None,
        actual_impact: float = None
    ) -> Optional[int]:
        """
        Mark a recommendation as implemented and track outcomes.

        Args:
            client_id: Client ID
            recommendation_id: Recommendation ID
            recommendation_type: Type of recommendation
            outcome_notes: Notes on implementation outcome
            actual_impact: Actual financial impact realized

        Returns:
            Implementation tracking ID if successful, None otherwise
        """
        logger.info(f"Marking recommendation {recommendation_id} as implemented for client {client_id}")

        query = """
            INSERT INTO recommendation_implementation
            (client_id, recommendation_id, recommendation_type,
             implementation_status, completed_date, outcome_notes, actual_impact)
            VALUES (?, ?, ?, 'completed', CURRENT_DATE, ?, ?)
        """

        params = (client_id, recommendation_id, recommendation_type, outcome_notes, actual_impact)

        try:
            impl_id = execute_insert(query, params)
            if impl_id:
                logger.info(f"Recommendation implementation tracked: ID {impl_id}")
            return impl_id
        except Exception as e:
            logger.error(f"Error tracking implementation: {e}")
            return None

    def start_implementation(
        self,
        client_id: int,
        recommendation_id: int,
        recommendation_type: str
    ) -> Optional[int]:
        """
        Mark a recommendation as implementation started.

        Args:
            client_id: Client ID
            recommendation_id: Recommendation ID
            recommendation_type: Type of recommendation

        Returns:
            Implementation tracking ID if successful, None otherwise
        """
        logger.info(f"Starting implementation of recommendation {recommendation_id}")

        query = """
            INSERT INTO recommendation_implementation
            (client_id, recommendation_id, recommendation_type,
             implementation_status, started_date)
            VALUES (?, ?, ?, 'in_progress', CURRENT_DATE)
        """

        params = (client_id, recommendation_id, recommendation_type)

        try:
            impl_id = execute_insert(query, params)
            return impl_id
        except Exception as e:
            logger.error(f"Error starting implementation tracking: {e}")
            return None

    def update_implementation_outcome(
        self,
        implementation_id: int,
        outcome_notes: str,
        actual_impact: float = None,
        lessons_learned: str = None
    ) -> bool:
        """
        Update implementation outcome and lessons learned.

        Args:
            implementation_id: Implementation tracking ID
            outcome_notes: Outcome description
            actual_impact: Actual financial impact
            lessons_learned: Lessons learned from implementation

        Returns:
            True if successful, False otherwise
        """
        query = """
            UPDATE recommendation_implementation
            SET implementation_status = 'completed',
                completed_date = CURRENT_DATE,
                outcome_notes = ?,
                actual_impact = ?,
                lessons_learned = ?
            WHERE id = ?
        """

        params = (outcome_notes, actual_impact, lessons_learned, implementation_id)

        try:
            affected_rows = execute_update(query, params)
            if affected_rows > 0:
                logger.info(f"Implementation outcome updated: ID {implementation_id}")
                return True
            return False
        except Exception as e:
            logger.error(f"Error updating implementation outcome: {e}")
            return False

    def get_client_feedback(
        self,
        client_id: int,
        recommendation_id: int = None,
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """
        Retrieve feedback from a specific client.

        Args:
            client_id: Client ID
            recommendation_id: Filter by recommendation ID (optional)
            limit: Maximum number of records

        Returns:
            List of feedback records
        """
        if recommendation_id:
            query = """
                SELECT * FROM client_feedback
                WHERE client_id = ? AND recommendation_id = ?
                ORDER BY submitted_date DESC
                LIMIT ?
            """
            params = (client_id, recommendation_id, limit)
        else:
            query = """
                SELECT * FROM client_feedback
                WHERE client_id = ?
                ORDER BY submitted_date DESC
                LIMIT ?
            """
            params = (client_id, limit)

        try:
            results = execute_query(query, params)
            logger.info(f"Retrieved {len(results)} feedback records for client {client_id}")
            return results
        except Exception as e:
            logger.error(f"Error retrieving client feedback: {e}")
            return []

    def get_recommendation_feedback_summary(
        self,
        recommendation_id: int
    ) -> Dict[str, Any]:
        """
        Generate feedback summary for a specific recommendation.

        Args:
            recommendation_id: Recommendation ID

        Returns:
            Summary statistics and feedback
        """
        query = """
            SELECT
                COUNT(*) as total_feedback,
                AVG(rating) as average_rating,
                SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,
                SUM(CASE WHEN sentiment = 'neutral' THEN 1 ELSE 0 END) as neutral_count,
                SUM(CASE WHEN sentiment = 'negative' THEN 1 ELSE 0 END) as negative_count
            FROM client_feedback
            WHERE recommendation_id = ?
        """

        try:
            results = execute_query(query, (recommendation_id,))
            if results:
                summary = results[0]
                logger.info(f"Generated feedback summary for recommendation {recommendation_id}")
                return summary
            return {}
        except Exception as e:
            logger.error(f"Error generating feedback summary: {e}")
            return {}

    def get_implementation_statistics(
        self,
        client_id: int = None
    ) -> Dict[str, Any]:
        """
        Get implementation statistics.

        Args:
            client_id: Filter by client ID (optional)

        Returns:
            Implementation statistics
        """
        if client_id:
            query = """
                SELECT
                    COUNT(*) as total_recommendations,
                    SUM(CASE WHEN implementation_status = 'completed' THEN 1 ELSE 0 END) as completed,
                    SUM(CASE WHEN implementation_status = 'in_progress' THEN 1 ELSE 0 END) as in_progress,
                    SUM(CASE WHEN implementation_status = 'not_started' THEN 1 ELSE 0 END) as not_started,
                    AVG(actual_impact) as average_impact
                FROM recommendation_implementation
                WHERE client_id = ?
            """
            params = (client_id,)
        else:
            query = """
                SELECT
                    COUNT(*) as total_recommendations,
                    SUM(CASE WHEN implementation_status = 'completed' THEN 1 ELSE 0 END) as completed,
                    SUM(CASE WHEN implementation_status = 'in_progress' THEN 1 ELSE 0 END) as in_progress,
                    SUM(CASE WHEN implementation_status = 'not_started' THEN 1 ELSE 0 END) as not_started,
                    AVG(actual_impact) as average_impact
                FROM recommendation_implementation
            """
            params = None

        try:
            results = execute_query(query, params)
            if results:
                return results[0]
            return {}
        except Exception as e:
            logger.error(f"Error getting implementation statistics: {e}")
            return {}

    def get_pending_clarifications(
        self,
        client_id: int = None
    ) -> List[Dict[str, Any]]:
        """
        Get pending clarification requests.

        Args:
            client_id: Filter by client ID (optional)

        Returns:
            List of pending clarification requests
        """
        if client_id:
            query = """
                SELECT * FROM client_feedback
                WHERE feedback_type = 'clarification_request'
                AND status = 'received'
                AND client_id = ?
                ORDER BY submitted_date ASC
            """
            params = (client_id,)
        else:
            query = """
                SELECT * FROM client_feedback
                WHERE feedback_type = 'clarification_request'
                AND status = 'received'
                ORDER BY submitted_date ASC
            """
            params = None

        try:
            results = execute_query(query, params)
            logger.info(f"Retrieved {len(results)} pending clarification requests")
            return results
        except Exception as e:
            logger.error(f"Error retrieving clarification requests: {e}")
            return []
