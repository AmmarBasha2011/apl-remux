"""مولّد تلقائياً — مكتبة remux لـ APL.

مكتبة rpipe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rpipe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REMUX_FUNCS = {
    "ربيب_اوديت_اوديت_لوجير": "rpipe.audit.AuditLogger",
    "ربيب_اوديت_اوديت_لوجير_سجل_سيكوريتي_يفينت": "rpipe.audit.AuditLogger.log_security_event",
    "ربيب_اوديت_اوديت_لوجير_سجل_سينتاكس_خطأ": "rpipe.audit.AuditLogger.log_syntax_error",
    "ربيب_اوديت_اوديت_لوجير_سجل_كوماند_الويد": "rpipe.audit.AuditLogger.log_command_allowed",
    "ربيب_اوديت_اوديت_لوجير_سجل_كوماند_خطأ": "rpipe.audit.AuditLogger.log_command_error",
    "ربيب_اوديت_اوديت_لوجير_سجل_كوماند_دينيد": "rpipe.audit.AuditLogger.log_command_denied",
    "ربيب_اوديت_اوديت_لوجير_سجل_كوماند_كومبليتيد": "rpipe.audit.AuditLogger.log_command_completed",
    "ربيب_اوديت_اوديت_يفينت": "rpipe.audit.AuditEvent",
    "ربيب_اوديت_اوديت_يفينت_إلى_جسون": "rpipe.audit.AuditEvent.to_json",
    "ربيب_اوديت_اوديت_يفينت_إلى_قاموس": "rpipe.audit.AuditEvent.to_dict",
    "ربيب_اوديت_جلب_اوديت_لوجير": "rpipe.audit.get_audit_logger",
    "ربيب_اوديت_ينيت_اوديت_لوجير": "rpipe.audit.init_audit_logger",
    "ربيب_بروتوكول_اقرأ_فرام": "rpipe.protocol.read_frame",
    "ربيب_بروتوكول_باك_فرام": "rpipe.protocol.pack_frame",
    "ربيب_بروتوكول_شغّل_ريكويست": "rpipe.protocol.RunRequest",
    "ربيب_بروتوكول_شغّل_ريكويست_إلى_قاموس": "rpipe.protocol.RunRequest.to_dict",
    "ربيب_بروتوكول_شغّل_ريكويست_فروم_قاموس": "rpipe.protocol.RunRequest.from_dict",
    "ربيب_بروتوكول_فرامينج_خطأ": "rpipe.protocol.FramingError",
    "ربيب_بوليسي_إعداد_بوليسي_إعداد_خطأ": "rpipe.policy_config.PolicyConfigError",
    "ربيب_بوليسي_إعداد_بوليسي_إعداد_لودير": "rpipe.policy_config.PolicyConfigLoader",
    "ربيب_بوليسي_إعداد_بوليسي_إعداد_لودير_حمّل_بوليسي": "rpipe.policy_config.PolicyConfigLoader.load_policy",
    "ربيب_بوليسي_إعداد_بوليسي_إعداد_لودير_حمّل_فروم_ملف": "rpipe.policy_config.PolicyConfigLoader.load_from_file",
    "ربيب_بوليسي_بوليسي": "rpipe.policy.Policy",
    "ربيب_بوليسي_بوليسي_خطأ": "rpipe.policy.PolicyError",
    "ربيب_بوليسي_فاليدات_كوماند": "rpipe.policy.validate_command",
    "ربيب_بوليسي_كابابيليتيس_فاليدات_كوماند_اجينست_كابابيليتيس": "rpipe.policy_capabilities.validate_command_against_capabilities",
    "ربيب_بيب_بارسير_بيب_بارس_خطأ": "rpipe.pipe_parser.PipeParseError",
    "ربيب_بيب_بارسير_بيبيلين": "rpipe.pipe_parser.Pipeline",
    "ربيب_بيب_بارسير_بيبيلين_بارسير": "rpipe.pipe_parser.PipelineParser",
    "ربيب_بيب_بارسير_بيبيلين_بارسير_بارس": "rpipe.pipe_parser.PipelineParser.parse",
    "ربيب_بيب_بارسير_فاليدات_بيبيلين_اجينست_كابابيليتيس": "rpipe.pipe_parser.validate_pipeline_against_capabilities",
    "ربيب_دايمون_R_بيب_دايمون": "rpipe.daemon.RPipeDaemon",
    "ربيب_دايمون_R_بيب_دايمون_هاندل_كلينت": "rpipe.daemon.RPipeDaemon.handle_client",
    "ربيب_دايمون_دايمون_خطأ": "rpipe.daemon.DaemonError",
    "ربيب_دايمون_سيرف": "rpipe.daemon.serve",
    "ربيب_سش_باكيند_SSH_بول": "rpipe.ssh_backend.SSHPool",
    "ربيب_سش_باكيند_SSH_بول_أغلق_كل": "rpipe.ssh_backend.SSHPool.close_all",
    "ربيب_سش_باكيند_SSH_بول_جلب": "rpipe.ssh_backend.SSHPool.get",
    "ربيب_سش_باكيند_SSH_خطأ": "rpipe.ssh_backend.SSHError",
    "ربيب_سش_باكيند_SSH_كون_ينتري": "rpipe.ssh_backend.SSHConnEntry",
    "ربيب_سش_باكيند_SSH_كونيكتيون_خطأ": "rpipe.ssh_backend.SSHConnectionError",
    "ربيب_سش_باكيند_SSH_يكسيكوتيون_خطأ": "rpipe.ssh_backend.SSHExecutionError",
    "ربيب_سش_باكيند_اسينك_SSH_باكيند": "rpipe.ssh_backend.AsyncSSHBackend",
    "ربيب_سش_باكيند_اسينك_SSH_باكيند_شغّل": "rpipe.ssh_backend.AsyncSSHBackend.run",
    "ربيب_سش_باكيند_شغّل_هاندل": "rpipe.ssh_backend.RunHandle",
    "ربيب_سش_باكيند_شغّل_هاندل_انتظار": "rpipe.ssh_backend.RunHandle.wait",
    "ربيب_سش_باكيند_شغّل_هاندل_كانسيل": "rpipe.ssh_backend.RunHandle.cancel",
    "ربيب_كابابيليتي_بوليسي_خطأ": "rpipe.capability.PolicyError",
    "ربيب_كابابيليتي_كابابيليتي": "rpipe.capability.Capability",
    "ربيب_كابابيليتي_كابابيليتي_ضبط": "rpipe.capability.CapabilitySet",
    "ربيب_كابابيليتي_كابابيليتي_ضبط_بيرميتس": "rpipe.capability.CapabilitySet.permits",
    "ربيب_كابابيليتي_كابابيليتي_ضبط_تشيك_الويد": "rpipe.capability.CapabilitySet.check_allowed",
    "ربيب_كابابيليتي_كابابيليتي_مطابقات": "rpipe.capability.Capability.matches",
    "ربيب_كابابيليتي_وبيراتيون_نوع": "rpipe.capability.OperationType",
    "ربيب_كلي_ريموكس_CLI": "rpipe.cli.RemuxCLI",
    "ربيب_كلي_ريموكس_CLI_إعداد_شو": "rpipe.cli.RemuxCLI.config_show",
    "ربيب_كلي_ريموكس_CLI_إعداد_ينيت": "rpipe.cli.RemuxCLI.config_init",
    "ربيب_كلي_ريموكس_CLI_بوليسي_إنشاء": "rpipe.cli.RemuxCLI.policy_create",
    "ربيب_كلي_ريموكس_CLI_بوليسي_شو": "rpipe.cli.RemuxCLI.policy_show",
    "ربيب_كلي_ريموكس_CLI_بوليسي_فاليدات": "rpipe.cli.RemuxCLI.policy_validate",
    "ربيب_كلي_ريموكس_CLI_بوليسي_قائمة": "rpipe.cli.RemuxCLI.policy_list",
    "ربيب_كلي_ريموكس_CLI_دايمون_إيقاف": "rpipe.cli.RemuxCLI.daemon_stop",
    "ربيب_كلي_ريموكس_CLI_دايمون_بدء": "rpipe.cli.RemuxCLI.daemon_start",
    "ربيب_كلي_ريموكس_CLI_دايمون_ستاتوس": "rpipe.cli.RemuxCLI.daemon_status",
    "ربيب_كلي_ريموكس_CLI_دايمون_لوجس": "rpipe.cli.RemuxCLI.daemon_logs",
    "ربيب_كلي_ريموكس_CLI_ستاتوس_معلومات": "rpipe.cli.RemuxCLI.status_info",
    "ربيب_كلي_ريموكس_CLI_ستاتوس_هيلث": "rpipe.cli.RemuxCLI.status_health",
    "ربيب_كلي_ريموكس_CLI_شغّل": "rpipe.cli.RemuxCLI.run",
    "ربيب_كلي_ريموكس_CLI_كلينت_باتش": "rpipe.cli.RemuxCLI.client_batch",
    "ربيب_كلي_ريموكس_CLI_كلينت_شغّل": "rpipe.cli.RemuxCLI.client_run",
    "ربيب_كلي_مين": "rpipe.cli.main",
    "ربيب_كلينت_سيسيون_شغّل_نتيجة": "rpipe.client_session.RunResult",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون": "rpipe.client_session.ClientSession",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_أغلق": "rpipe.client_session.ClientSession.close",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_اسينك_أغلق": "rpipe.client_session.ClientSession.async_close",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_انتظار_فور_شغّل": "rpipe.client_session.ClientSession.wait_for_run",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_بومب_ريسبونسيس": "rpipe.client_session.ClientSession.pump_responses",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_جلب_اكتيف_رونس": "rpipe.client_session.ClientSession.get_active_runs",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_جلب_نتيجة": "rpipe.client_session.ClientSession.get_result",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_سيند_ستدين": "rpipe.client_session.ClientSession.send_stdin",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_شغّل_كوماند": "rpipe.client_session.ClientSession.run_command",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_ضبط_اوتبوت_رد_نداء": "rpipe.client_session.ClientSession.set_output_callback",
    "ربيب_كلينت_سيسيون_كلينت_سيسيون_كانسيل_كوماند": "rpipe.client_session.ClientSession.cancel_command",
    "ربيب_كلينت_مين": "rpipe.client.main",
    "ربيب_كوماند_بارسير_بارس_خطأ": "rpipe.command_parser.ParseError",
    "ربيب_كوماند_بارسير_بارسيد_كوماند": "rpipe.command_parser.ParsedCommand",
    "ربيب_كوماند_بارسير_كوماند_بارسير": "rpipe.command_parser.CommandParser",
    "ربيب_كوماند_بارسير_كوماند_بارسير_بارس": "rpipe.command_parser.CommandParser.parse",
    "ربيب_كوماند_بارسير_ونسوبورتيد_سينتاكس_خطأ": "rpipe.command_parser.UnsupportedSyntaxError",
    "ربيب_كونيكتيون_ماناجير_إعادة_محاولة_إعداد": "rpipe.connection_manager.RetryConfig",
    "ربيب_كونيكتيون_ماناجير_سيركويت_بريكير": "rpipe.connection_manager.CircuitBreaker",
    "ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_إعداد": "rpipe.connection_manager.CircuitBreakerConfig",
    "ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_جلب_حالة": "rpipe.connection_manager.CircuitBreaker.get_state",
    "ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_ريكورد_سوكسيس": "rpipe.connection_manager.CircuitBreaker.record_success",
    "ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_ريكورد_فيلور": "rpipe.connection_manager.CircuitBreaker.record_failure",
    "ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_شاولد_محاولة": "rpipe.connection_manager.CircuitBreaker.should_attempt",
    "ربيب_كونيكتيون_ماناجير_سيركويت_حالة": "rpipe.connection_manager.CircuitState",
    "ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير": "rpipe.connection_manager.ConnectionManager",
    "ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_جلب_سيركويت_بريكير": "rpipe.connection_manager.ConnectionManager.get_circuit_breaker",
    "ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_جلب_هوست_ستاتوس": "rpipe.connection_manager.ConnectionManager.get_host_status",
    "ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ريسيت_كل": "rpipe.connection_manager.ConnectionManager.reset_all",
    "ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ريسيت_هوست": "rpipe.connection_manager.ConnectionManager.reset_host",
    "ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_يكسيكوت_ويث_إعادة_محاولة": "rpipe.connection_manager.ConnectionManager.execute_with_retry",
    "ربيب_معدل_ليميتير_معدل_حد_إعداد": "rpipe.rate_limiter.RateLimitConfig",
    "ربيب_معدل_ليميتير_معدل_ليميتير": "rpipe.rate_limiter.RateLimiter",
    "ربيب_معدل_ليميتير_معدل_ليميتير_تري_اكوير": "rpipe.rate_limiter.RateLimiter.try_acquire",
    "ربيب_معدل_ليميتير_معدل_ليميتير_جلب_ستاتوس": "rpipe.rate_limiter.RateLimiter.get_status",
    "ربيب_معدل_ليميتير_معدل_ليميتير_جلب_كل_كلينتس": "rpipe.rate_limiter.RateLimiter.get_all_clients",
    "ربيب_معدل_ليميتير_معدل_ليميتير_ريسيت_كل": "rpipe.rate_limiter.RateLimiter.reset_all",
    "ربيب_معدل_ليميتير_معدل_ليميتير_ريسيت_كلينت": "rpipe.rate_limiter.RateLimiter.reset_client",
    "ربيب_معدل_ليميتير_معدل_ليميتير_ضبط_ينفورك": "rpipe.rate_limiter.RateLimiter.set_enforce",
    "ربيب_معدل_ليميتير_معدل_ليميتير_هل_الويد": "rpipe.rate_limiter.RateLimiter.is_allowed",
    "ربيب_يكسيكوتيون_فاليدات_كود": "rpipe.execution.validate_cwd",
    "ربيب_يكسيكوتيون_فاليدات_كوماند_يكسيكوتيون": "rpipe.execution.validate_command_execution",
    "ربيب_يكسيكوتيون_فاليدات_ينف": "rpipe.execution.validate_env",
    "ربيب_يكسيكوتيون_كوماند_يكسيكوتيون_خطأ": "rpipe.execution.CommandExecutionError",
}

REMUX_CONSTS = {
    "ربيب_بروتوكول_TYPE_ERROR": "rpipe.protocol.TYPE_ERROR",
    "ربيب_بروتوكول_TYPE_EXIT": "rpipe.protocol.TYPE_EXIT",
    "ربيب_بروتوكول_TYPE_META": "rpipe.protocol.TYPE_META",
    "ربيب_بروتوكول_TYPE_RUN_REQ": "rpipe.protocol.TYPE_RUN_REQ",
    "ربيب_بروتوكول_TYPE_STDIN": "rpipe.protocol.TYPE_STDIN",
    "ربيب_بروتوكول_TYPE_ستداوت": "rpipe.protocol.TYPE_STDOUT",
    "ربيب_بروتوكول_TYPE_ستدير": "rpipe.protocol.TYPE_STDERR",
    "ربيب_بروتوكول_TYPE_كانسيل": "rpipe.protocol.TYPE_CANCEL",
    "ربيب_دايمون_TYPE_ERROR": "rpipe.daemon.TYPE_ERROR",
    "ربيب_دايمون_TYPE_EXIT": "rpipe.daemon.TYPE_EXIT",
    "ربيب_دايمون_TYPE_META": "rpipe.daemon.TYPE_META",
    "ربيب_دايمون_TYPE_RUN_REQ": "rpipe.daemon.TYPE_RUN_REQ",
    "ربيب_دايمون_TYPE_STDIN": "rpipe.daemon.TYPE_STDIN",
    "ربيب_دايمون_TYPE_ستداوت": "rpipe.daemon.TYPE_STDOUT",
    "ربيب_دايمون_TYPE_ستدير": "rpipe.daemon.TYPE_STDERR",
    "ربيب_دايمون_TYPE_كانسيل": "rpipe.daemon.TYPE_CANCEL",
    "ربيب_كلينت_TYPE_ERROR": "rpipe.client.TYPE_ERROR",
    "ربيب_كلينت_TYPE_EXIT": "rpipe.client.TYPE_EXIT",
    "ربيب_كلينت_TYPE_META": "rpipe.client.TYPE_META",
    "ربيب_كلينت_TYPE_RUN_REQ": "rpipe.client.TYPE_RUN_REQ",
    "ربيب_كلينت_TYPE_STDIN": "rpipe.client.TYPE_STDIN",
    "ربيب_كلينت_TYPE_ستداوت": "rpipe.client.TYPE_STDOUT",
    "ربيب_كلينت_TYPE_ستدير": "rpipe.client.TYPE_STDERR",
    "ربيب_كلينت_TYPE_كانسيل": "rpipe.client.TYPE_CANCEL",
    "ربيب_كلينت_سيسيون_TYPE_ERROR": "rpipe.client_session.TYPE_ERROR",
    "ربيب_كلينت_سيسيون_TYPE_EXIT": "rpipe.client_session.TYPE_EXIT",
    "ربيب_كلينت_سيسيون_TYPE_META": "rpipe.client_session.TYPE_META",
    "ربيب_كلينت_سيسيون_TYPE_RUN_REQ": "rpipe.client_session.TYPE_RUN_REQ",
    "ربيب_كلينت_سيسيون_TYPE_STDIN": "rpipe.client_session.TYPE_STDIN",
    "ربيب_كلينت_سيسيون_TYPE_ستداوت": "rpipe.client_session.TYPE_STDOUT",
    "ربيب_كلينت_سيسيون_TYPE_ستدير": "rpipe.client_session.TYPE_STDERR",
    "ربيب_كلينت_سيسيون_TYPE_كانسيل": "rpipe.client_session.TYPE_CANCEL",
}

IMPORT_MODULES = ['rpipe', 'rpipe.audit', 'rpipe.capability', 'rpipe.cli', 'rpipe.client', 'rpipe.client_session', 'rpipe.command_parser', 'rpipe.connection_manager', 'rpipe.daemon', 'rpipe.execution', 'rpipe.pipe_parser', 'rpipe.policy', 'rpipe.policy_capabilities', 'rpipe.policy_config', 'rpipe.protocol', 'rpipe.rate_limiter', 'rpipe.ssh_backend']
IMPORT_CHECK = r"(?<![\w.])(?:rpipe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REMUX_HELP = [
    "# remux - مكتبة rpipe للغة APL",
]

_REMUX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _remux_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REMUX_CONSTS:
        return REMUX_CONSTS[word]
    if word in REMUX_FUNCS:
        return REMUX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REMUX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REMUX_TOKEN.sub(_remux_replace, text)
