"""
Approval Manager - Handles advisor approval workflows for wealth recommendations.
Ensures human oversight for critical wealth management decisions.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
from utils.logger import setup_logger
from utils.database import execute_query, execute_insert, execute_update

logger = setup_logger(__name__)


class ApprovalManager:
    """
    Manages approval workflows for wealth management recommendations.
    Ensures advisor oversight before implementing significant wealth strategies.
    """

    def __init__(self):
        """Initialize the approval manager."""
        logger.info("Approval Manager initialized")
        self._initialize_approval_tables()

    def _initialize_approval_tables(self):
        """Create approval tracking tables if they don't exist."""
        from utils.database import get_db_connection, close_db_connection

        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Approval requests table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS approval_requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER NOT NULL,
                    advisor_id INTEGER,
                    request_type TEXT NOT NULL,
                    recommendation_summary TEXT NOT NULL,
                    full_recommendation TEXT,
                    estimated_impact REAL,
                    priority TEXT DEFAULT 'medium',
                    status TEXT DEFAULT 'pending',
                    submitted_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    reviewed_date TIMESTAMP,
                    reviewer_notes TEXT,
                    FOREIGN KEY (client_id) REFERENCES clients(id),
                    FOREIGN KEY (advisor_id) REFERENCES wealth_advisors(id)
                )
            """)

            conn.commit()
            logger.debug("Approval tables initialized")

        except Exception as e:
            logger.error(f"Error initializing approval tables: {e}")
            if conn:
                conn.rollback()
        finally:
            if conn:
                close_db_connection(conn)

    def submit_for_approval(
        self,
        client_id: int,
        request_type: str,
        recommendation_summary: str,
        full_recommendation: str = None,
        estimated_impact: float = None,
        priority: str = 'medium',
        advisor_id: int = None
    ) -> Optional[int]:
        """
        Submit a wealth recommendation for advisor approval.

        Args:
            client_id: Client ID
            request_type: Type of recommendation (strategy, preservation, legacy, etc.)
            recommendation_summary: Brief summary of the recommendation
            full_recommendation: Complete recommendation details
            estimated_impact: Estimated financial impact
            priority: Priority level (low, medium, high, critical)
            advisor_id: Specific advisor to route to (optional)

        Returns:
            Approval request ID if successful, None otherwise
        """
        logger.info(f"Submitting approval request for client {client_id}, type: {request_type}")

        query = """
            INSERT INTO approval_requests
            (client_id, advisor_id, request_type, recommendation_summary,
             full_recommendation, estimated_impact, priority, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')
        """

        params = (
            client_id,
            advisor_id,
            request_type,
            recommendation_summary,
            full_recommendation,
            estimated_impact,
            priority
        )

        try:
            approval_id = execute_insert(query, params)
            if approval_id:
                logger.info(f"Approval request submitted successfully: ID {approval_id}")
            return approval_id
        except Exception as e:
            logger.error(f"Error submitting approval request: {e}")
            return None

    def approve_recommendation(
        self,
        approval_id: int,
        advisor_id: int,
        notes: str = None
    ) -> bool:
        """
        Approve a wealth recommendation.

        Args:
            approval_id: Approval request ID
            advisor_id: ID of advisor approving
            notes: Optional approval notes

        Returns:
            True if successful, False otherwise
        """
        logger.info(f"Approving recommendation {approval_id} by advisor {advisor_id}")

        query = """
            UPDATE approval_requests
            SET status = 'approved',
                advisor_id = ?,
                reviewed_date = CURRENT_TIMESTAMP,
                reviewer_notes = ?
            WHERE id = ? AND status = 'pending'
        """

        params = (advisor_id, notes, approval_id)

        try:
            affected_rows = execute_update(query, params)
            if affected_rows > 0:
                logger.info(f"Recommendation {approval_id} approved successfully")
                return True
            else:
                logger.warning(f"No pending recommendation found with ID {approval_id}")
                return False
        except Exception as e:
            logger.error(f"Error approving recommendation: {e}")
            return False

    def reject_recommendation(
        self,
        approval_id: int,
        advisor_id: int,
        reason: str
    ) -> bool:
        """
        Reject a wealth recommendation.

        Args:
            approval_id: Approval request ID
            advisor_id: ID of advisor rejecting
            reason: Reason for rejection

        Returns:
            True if successful, False otherwise
        """
        logger.info(f"Rejecting recommendation {approval_id} by advisor {advisor_id}")

        query = """
            UPDATE approval_requests
            SET status = 'rejected',
                advisor_id = ?,
                reviewed_date = CURRENT_TIMESTAMP,
                reviewer_notes = ?
            WHERE id = ? AND status = 'pending'
        """

        params = (advisor_id, reason, approval_id)

        try:
            affected_rows = execute_update(query, params)
            if affected_rows > 0:
                logger.info(f"Recommendation {approval_id} rejected successfully")
                return True
            else:
                logger.warning(f"No pending recommendation found with ID {approval_id}")
                return False
        except Exception as e:
            logger.error(f"Error rejecting recommendation: {e}")
            return False

    def request_revision(
        self,
        approval_id: int,
        advisor_id: int,
        revision_notes: str
    ) -> bool:
        """
        Request revisions to a wealth recommendation.

        Args:
            approval_id: Approval request ID
            advisor_id: ID of advisor requesting revision
            revision_notes: Notes on requested changes

        Returns:
            True if successful, False otherwise
        """
        logger.info(f"Requesting revision for recommendation {approval_id}")

        query = """
            UPDATE approval_requests
            SET status = 'revision_requested',
                advisor_id = ?,
                reviewed_date = CURRENT_TIMESTAMP,
                reviewer_notes = ?
            WHERE id = ? AND status = 'pending'
        """

        params = (advisor_id, revision_notes, approval_id)

        try:
            affected_rows = execute_update(query, params)
            if affected_rows > 0:
                logger.info(f"Revision requested for recommendation {approval_id}")
                return True
            return False
        except Exception as e:
            logger.error(f"Error requesting revision: {e}")
            return False

    def get_pending_approvals(
        self,
        advisor_id: int = None,
        priority: str = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve pending approval requests.

        Args:
            advisor_id: Filter by specific advisor (optional)
            priority: Filter by priority level (optional)

        Returns:
            List of pending approval requests
        """
        logger.info("Retrieving pending approvals")

        conditions = ["status = 'pending'"]
        params = []

        if advisor_id:
            conditions.append("advisor_id = ?")
            params.append(advisor_id)

        if priority:
            conditions.append("priority = ?")
            params.append(priority)

        where_clause = " AND ".join(conditions)
        query = f"""
            SELECT * FROM approval_requests
            WHERE {where_clause}
            ORDER BY
                CASE priority
                    WHEN 'critical' THEN 1
                    WHEN 'high' THEN 2
                    WHEN 'medium' THEN 3
                    WHEN 'low' THEN 4
                END,
                submitted_date ASC
        """

        try:
            results = execute_query(query, tuple(params) if params else None)
            logger.info(f"Retrieved {len(results)} pending approvals")
            return results
        except Exception as e:
            logger.error(f"Error retrieving pending approvals: {e}")
            return []

    def get_approval_status(self, approval_id: int) -> Optional[Dict[str, Any]]:
        """
        Get the status of a specific approval request.

        Args:
            approval_id: Approval request ID

        Returns:
            Approval request details or None if not found
        """
        query = "SELECT * FROM approval_requests WHERE id = ?"
        results = execute_query(query, (approval_id,))

        if results:
            return results[0]
        return None

    def get_client_approval_history(
        self,
        client_id: int,
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """
        Get approval history for a specific client.

        Args:
            client_id: Client ID
            limit: Maximum number of records to return

        Returns:
            List of approval requests for the client
        """
        query = """
            SELECT * FROM approval_requests
            WHERE client_id = ?
            ORDER BY submitted_date DESC
            LIMIT ?
        """

        try:
            results = execute_query(query, (client_id, limit))
            logger.info(f"Retrieved {len(results)} approval records for client {client_id}")
            return results
        except Exception as e:
            logger.error(f"Error retrieving client approval history: {e}")
            return []
