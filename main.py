from audit_manager import log_access, generate_report

log_access("user_01", 0.92, "success")
log_access("user_02", 0.61, "failed")
generate_report()

