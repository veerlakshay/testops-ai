from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from .db import SessionLocal
from .models import User, TestSuite, TestCase, TestRun, TestResult, Analysis
from .security import get_password_hash


def seed(db: Session) -> None:
    if not db.query(User).filter(User.email == "admin@example.com").first():
        db.add(User(email="admin@example.com", password_hash=get_password_hash("admin123"), role="admin"))
    if not db.query(User).filter(User.email == "user@example.com").first():
        db.add(User(email="user@example.com", password_hash=get_password_hash("user123"), role="user"))
    db.commit()

    if db.query(TestSuite).count() == 0:
        api_suite = TestSuite(name="API Suite", type="api")
        ui_suite = TestSuite(name="UI Suite", type="ui")
        db.add_all([api_suite, ui_suite])
        db.commit()
        db.refresh(api_suite)
        db.refresh(ui_suite)

        api_cases = [
            TestCase(suite_id=api_suite.id, name=f"API Test {i}", tags="smoke,api", owner="qa")
            for i in range(1, 11)
        ]
        ui_cases = [
            TestCase(suite_id=ui_suite.id, name=f"UI Test {i}", tags="ui,regression", owner="qa")
            for i in range(1, 11)
        ]
        db.add_all(api_cases + ui_cases)
        db.commit()

        # Historical runs
        base_time = datetime.utcnow() - timedelta(days=3)
        for i, suite in enumerate([api_suite, ui_suite], start=1):
            run = TestRun(
                suite_id=suite.id,
                status="passed" if i % 2 == 0 else "failed",
                started_at=base_time + timedelta(hours=i),
                finished_at=base_time + timedelta(hours=i, minutes=5),
                duration_ms=5 * 60 * 1000,
            )
            db.add(run)
            db.commit()
            db.refresh(run)

            # Results
            for case in db.query(TestCase).filter(TestCase.suite_id == suite.id).limit(5).all():
                res_status = "passed" if (case.id + i) % 3 != 0 else "failed"
                result = TestResult(
                    run_id=run.id,
                    case_id=case.id,
                    status=res_status,
                    duration_ms=1200,
                    raw_log_path=f"/logs/{suite.type}/case_{case.id}.log",
                )
                db.add(result)
                db.commit()
                db.refresh(result)

                if res_status == "failed":
                    db.add(
                        Analysis(
                            result_id=result.id,
                            probable_cause="Element not found: #login-btn",
                            severity="normal",
                            suggested_fix="Wait for element or update selector",
                            confidence=0.75,
                            model="heuristic",
                        )
                    )
                    db.commit()


if __name__ == "__main__":
    db = SessionLocal()
    try:
        seed(db)
        print("Seed completed")
    finally:
        db.close()

