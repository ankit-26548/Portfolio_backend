



def soft_delete(obj):
    if getattr(obj, "is_active", False):
        obj.is_active = False
        obj.save(update_fields=["is_active", "updated_at"])

