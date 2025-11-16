from typing import List, Optional, Tuple
from sqlalchemy import func, desc
from .. import db
from ..models import Review


def create_review(title: str, content: str, rating: int, category: str) -> Review:
    review = Review(
        title=title,
        content=content,
        rating=int(rating),
        category=category,
    )
    db.session.add(review)
    db.session.commit()
    return review


# (기존 get_reviews는 필요 없으면 삭제해도 되지만, 혹시 몰라 남겨둔 버전)
def get_reviews(
    search: Optional[str] = None,
    category: Optional[str] = None,
    sort: str = "latest",
) -> List[Review]:
    query = Review.query

    if search:
        like_pattern = f"%{search}%"
        query = query.filter(
            (Review.title.ilike(like_pattern)) | (Review.content.ilike(like_pattern))
        )

    if category in ("book", "movie"):
        query = query.filter(Review.category == category)

    if sort == "rating_desc":
        query = query.order_by(desc(Review.rating), desc(Review.created_at))
    else:  # latest
        query = query.order_by(desc(Review.created_at))

    return query.all()


# ✅ 페이지네이션 버전
def get_reviews_paginated(
    search: Optional[str] = None,
    category: Optional[str] = None,
    sort: str = "latest",
    page: int = 1,
    per_page: int = 5,
):
    query = Review.query

    if search:
        like_pattern = f"%{search}%"
        query = query.filter(
            (Review.title.ilike(like_pattern)) | (Review.content.ilike(like_pattern))
        )

    if category in ("book", "movie"):
        query = query.filter(Review.category == category)

    if sort == "rating_desc":
        query = query.order_by(desc(Review.rating), desc(Review.created_at))
    else:  # latest
        query = query.order_by(desc(Review.created_at))

    # Flask-SQLAlchemy 3 스타일 페이지네이션
    pagination = db.paginate(query, page=page, per_page=per_page, error_out=False)
    return pagination


def get_review_by_id(review_id: int) -> Optional[Review]:
    return Review.query.get(review_id)


def update_review(review_id: int, content: str, rating: int, category: str) -> Optional[Review]:
    review = get_review_by_id(review_id)
    if not review:
        return None

    review.content = content
    review.rating = int(rating)
    review.category = category
    db.session.commit()
    return review


def delete_review(review_id: int) -> bool:
    review = get_review_by_id(review_id)
    if not review:
        return False

    db.session.delete(review)
    db.session.commit()
    return True


def get_average_rating() -> Tuple[float, int]:
    avg_rating = db.session.query(func.avg(Review.rating)).scalar()
    count = Review.query.count()
    return (float(avg_rating) if avg_rating is not None else 0.0, count)
