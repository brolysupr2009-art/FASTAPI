from mysite.database.models import UserProfile, Category, Product, ProductImage, Review, RefreshToken
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.product_name, Product.product_name]


class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [ProductImage.product_id]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id]


class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.token_user]