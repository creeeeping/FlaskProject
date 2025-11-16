from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
)
from ..services import review_service as service

review_bp = Blueprint("reviews", __name__)


@review_bp.route("/", methods=["GET"])
def index():
    search = request.args.get("search", "", type=str)
    category = request.args.get("category", "", type=str)
    sort = request.args.get("sort", "latest", type=str)
    # 페이지네이션 추가 (수정))
    page = request.args.get("page", 1, type=int)
    per_page = 5  

    pagination = service.get_reviews_paginated(
        search=search,
        category=category,
        sort=sort,
        page=page,
        per_page=per_page,
    )

    reviews = pagination.items
    avg_rating, count = service.get_average_rating()

    return render_template(
        "index.html",
        reviews=reviews,
        pagination=pagination,  
        avg_rating=avg_rating,
        review_count=count,
        search=search,
        category=category,
        sort=sort,
    )



@review_bp.route("/reviews/new", methods=["GET", "POST"])
def new_review():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        rating = request.form.get("rating", "").strip()
        category = request.form.get("category", "book")

        # 간단한 유효성 검사
        if not title or not content or not rating:
            flash("제목, 내용, 별점을 모두 입력해 주세요.", "error")
            return redirect(url_for("reviews.new_review"))

        try:
            rating_int = int(rating)
            if rating_int < 1 or rating_int > 5:
                raise ValueError
        except ValueError:
            flash("별점은 1~5 사이의 정수여야 합니다.", "error")
            return redirect(url_for("reviews.new_review"))

        service.create_review(title, content, rating_int, category)
        flash("리뷰가 등록되었습니다.", "success")
        return redirect(url_for("reviews.index"))

    return render_template("new.html")


@review_bp.route("/reviews/<int:review_id>/edit", methods=["GET", "POST"])
def edit_review(review_id):
    review = service.get_review_by_id(review_id)
    if not review:
        flash("존재하지 않는 리뷰입니다.", "error")
        return redirect(url_for("reviews.index"))

    if request.method == "POST":
        content = request.form.get("content", "").strip()
        rating = request.form.get("rating", "").strip()
        category = request.form.get("category", "book")

        if not content or not rating:
            flash("내용과 별점을 모두 입력해 주세요.", "error")
            return redirect(url_for("reviews.edit_review", review_id=review_id))

        try:
            rating_int = int(rating)
            if rating_int < 1 or rating_int > 5:
                raise ValueError
        except ValueError:
            flash("별점은 1~5 사이의 정수여야 합니다.", "error")
            return redirect(url_for("reviews.edit_review", review_id=review_id))

        updated = service.update_review(review_id, content, rating_int, category)
        if not updated:
            flash("리뷰 수정에 실패했습니다.", "error")
        else:
            flash("리뷰가 수정되었습니다.", "success")
        return redirect(url_for("reviews.index"))

    return render_template("edit.html", review=review)


@review_bp.route("/reviews/<int:review_id>/delete", methods=["POST"])
def delete_review(review_id):
    ok = service.delete_review(review_id)
    if ok:
        flash("리뷰가 삭제되었습니다.", "success")
    else:
        flash("리뷰 삭제에 실패했습니다.", "error")
    return redirect(url_for("reviews.index"))
