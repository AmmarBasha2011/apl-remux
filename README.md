Last updated: 2026-12-08

# مكتبة remux للغة APL

مكتبة rpipe للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rpipe`.

## التثبيت

```
عمار مكتبة تحميل remux
```

أو من داخل مشروعك:

```apl
استورد rpipe
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rpipe`، فلازم تكون متسطبة:

```
pip install remux
```

## الكلمات اللي بتضيفها

**148 عنصراً عربياً** (الدوال: 116، الثوابت: 32).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ربيب_اوديت_اوديت_لوجير` | `rpipe.audit.AuditLogger` | دالة |
| `ربيب_اوديت_اوديت_لوجير_سجل_سيكوريتي_يفينت` | `rpipe.audit.AuditLogger.log_security_event` | دالة |
| `ربيب_اوديت_اوديت_لوجير_سجل_سينتاكس_خطأ` | `rpipe.audit.AuditLogger.log_syntax_error` | دالة |
| `ربيب_اوديت_اوديت_لوجير_سجل_كوماند_الويد` | `rpipe.audit.AuditLogger.log_command_allowed` | دالة |
| `ربيب_اوديت_اوديت_لوجير_سجل_كوماند_خطأ` | `rpipe.audit.AuditLogger.log_command_error` | دالة |
| `ربيب_اوديت_اوديت_لوجير_سجل_كوماند_دينيد` | `rpipe.audit.AuditLogger.log_command_denied` | دالة |
| `ربيب_اوديت_اوديت_لوجير_سجل_كوماند_كومبليتيد` | `rpipe.audit.AuditLogger.log_command_completed` | دالة |
| `ربيب_اوديت_اوديت_يفينت` | `rpipe.audit.AuditEvent` | دالة |
| `ربيب_اوديت_اوديت_يفينت_إلى_جسون` | `rpipe.audit.AuditEvent.to_json` | دالة |
| `ربيب_اوديت_اوديت_يفينت_إلى_قاموس` | `rpipe.audit.AuditEvent.to_dict` | دالة |
| `ربيب_اوديت_جلب_اوديت_لوجير` | `rpipe.audit.get_audit_logger` | دالة |
| `ربيب_اوديت_ينيت_اوديت_لوجير` | `rpipe.audit.init_audit_logger` | دالة |
| `ربيب_بروتوكول_اقرأ_فرام` | `rpipe.protocol.read_frame` | دالة |
| `ربيب_بروتوكول_باك_فرام` | `rpipe.protocol.pack_frame` | دالة |
| `ربيب_بروتوكول_شغّل_ريكويست` | `rpipe.protocol.RunRequest` | دالة |
| `ربيب_بروتوكول_شغّل_ريكويست_إلى_قاموس` | `rpipe.protocol.RunRequest.to_dict` | دالة |
| `ربيب_بروتوكول_شغّل_ريكويست_فروم_قاموس` | `rpipe.protocol.RunRequest.from_dict` | دالة |
| `ربيب_بروتوكول_فرامينج_خطأ` | `rpipe.protocol.FramingError` | دالة |
| `ربيب_بوليسي_إعداد_بوليسي_إعداد_خطأ` | `rpipe.policy_config.PolicyConfigError` | دالة |
| `ربيب_بوليسي_إعداد_بوليسي_إعداد_لودير` | `rpipe.policy_config.PolicyConfigLoader` | دالة |
| `ربيب_بوليسي_إعداد_بوليسي_إعداد_لودير_حمّل_بوليسي` | `rpipe.policy_config.PolicyConfigLoader.load_policy` | دالة |
| `ربيب_بوليسي_إعداد_بوليسي_إعداد_لودير_حمّل_فروم_ملف` | `rpipe.policy_config.PolicyConfigLoader.load_from_file` | دالة |
| `ربيب_بوليسي_بوليسي` | `rpipe.policy.Policy` | دالة |
| `ربيب_بوليسي_بوليسي_خطأ` | `rpipe.policy.PolicyError` | دالة |
| `ربيب_بوليسي_فاليدات_كوماند` | `rpipe.policy.validate_command` | دالة |
| `ربيب_بوليسي_كابابيليتيس_فاليدات_كوماند_اجينست_كابابيليتيس` | `rpipe.policy_capabilities.validate_command_against_capabilities` | دالة |
| `ربيب_بيب_بارسير_بيب_بارس_خطأ` | `rpipe.pipe_parser.PipeParseError` | دالة |
| `ربيب_بيب_بارسير_بيبيلين` | `rpipe.pipe_parser.Pipeline` | دالة |
| `ربيب_بيب_بارسير_بيبيلين_بارسير` | `rpipe.pipe_parser.PipelineParser` | دالة |
| `ربيب_بيب_بارسير_بيبيلين_بارسير_بارس` | `rpipe.pipe_parser.PipelineParser.parse` | دالة |
| `ربيب_بيب_بارسير_فاليدات_بيبيلين_اجينست_كابابيليتيس` | `rpipe.pipe_parser.validate_pipeline_against_capabilities` | دالة |
| `ربيب_دايمون_R_بيب_دايمون` | `rpipe.daemon.RPipeDaemon` | دالة |
| `ربيب_دايمون_R_بيب_دايمون_هاندل_كلينت` | `rpipe.daemon.RPipeDaemon.handle_client` | دالة |
| `ربيب_دايمون_دايمون_خطأ` | `rpipe.daemon.DaemonError` | دالة |
| `ربيب_دايمون_سيرف` | `rpipe.daemon.serve` | دالة |
| `ربيب_سش_باكيند_SSH_بول` | `rpipe.ssh_backend.SSHPool` | دالة |
| `ربيب_سش_باكيند_SSH_بول_أغلق_كل` | `rpipe.ssh_backend.SSHPool.close_all` | دالة |
| `ربيب_سش_باكيند_SSH_بول_جلب` | `rpipe.ssh_backend.SSHPool.get` | دالة |
| `ربيب_سش_باكيند_SSH_خطأ` | `rpipe.ssh_backend.SSHError` | دالة |
| `ربيب_سش_باكيند_SSH_كون_ينتري` | `rpipe.ssh_backend.SSHConnEntry` | دالة |
| `ربيب_سش_باكيند_SSH_كونيكتيون_خطأ` | `rpipe.ssh_backend.SSHConnectionError` | دالة |
| `ربيب_سش_باكيند_SSH_يكسيكوتيون_خطأ` | `rpipe.ssh_backend.SSHExecutionError` | دالة |
| `ربيب_سش_باكيند_اسينك_SSH_باكيند` | `rpipe.ssh_backend.AsyncSSHBackend` | دالة |
| `ربيب_سش_باكيند_اسينك_SSH_باكيند_شغّل` | `rpipe.ssh_backend.AsyncSSHBackend.run` | دالة |
| `ربيب_سش_باكيند_شغّل_هاندل` | `rpipe.ssh_backend.RunHandle` | دالة |
| `ربيب_سش_باكيند_شغّل_هاندل_انتظار` | `rpipe.ssh_backend.RunHandle.wait` | دالة |
| `ربيب_سش_باكيند_شغّل_هاندل_كانسيل` | `rpipe.ssh_backend.RunHandle.cancel` | دالة |
| `ربيب_كابابيليتي_بوليسي_خطأ` | `rpipe.capability.PolicyError` | دالة |
| `ربيب_كابابيليتي_كابابيليتي` | `rpipe.capability.Capability` | دالة |
| `ربيب_كابابيليتي_كابابيليتي_ضبط` | `rpipe.capability.CapabilitySet` | دالة |
| `ربيب_كابابيليتي_كابابيليتي_ضبط_بيرميتس` | `rpipe.capability.CapabilitySet.permits` | دالة |
| `ربيب_كابابيليتي_كابابيليتي_ضبط_تشيك_الويد` | `rpipe.capability.CapabilitySet.check_allowed` | دالة |
| `ربيب_كابابيليتي_كابابيليتي_مطابقات` | `rpipe.capability.Capability.matches` | دالة |
| `ربيب_كابابيليتي_وبيراتيون_نوع` | `rpipe.capability.OperationType` | دالة |
| `ربيب_كلي_ريموكس_CLI` | `rpipe.cli.RemuxCLI` | دالة |
| `ربيب_كلي_ريموكس_CLI_إعداد_شو` | `rpipe.cli.RemuxCLI.config_show` | دالة |
| `ربيب_كلي_ريموكس_CLI_إعداد_ينيت` | `rpipe.cli.RemuxCLI.config_init` | دالة |
| `ربيب_كلي_ريموكس_CLI_بوليسي_إنشاء` | `rpipe.cli.RemuxCLI.policy_create` | دالة |
| `ربيب_كلي_ريموكس_CLI_بوليسي_شو` | `rpipe.cli.RemuxCLI.policy_show` | دالة |
| `ربيب_كلي_ريموكس_CLI_بوليسي_فاليدات` | `rpipe.cli.RemuxCLI.policy_validate` | دالة |
| `ربيب_كلي_ريموكس_CLI_بوليسي_قائمة` | `rpipe.cli.RemuxCLI.policy_list` | دالة |
| `ربيب_كلي_ريموكس_CLI_دايمون_إيقاف` | `rpipe.cli.RemuxCLI.daemon_stop` | دالة |
| `ربيب_كلي_ريموكس_CLI_دايمون_بدء` | `rpipe.cli.RemuxCLI.daemon_start` | دالة |
| `ربيب_كلي_ريموكس_CLI_دايمون_ستاتوس` | `rpipe.cli.RemuxCLI.daemon_status` | دالة |
| `ربيب_كلي_ريموكس_CLI_دايمون_لوجس` | `rpipe.cli.RemuxCLI.daemon_logs` | دالة |
| `ربيب_كلي_ريموكس_CLI_ستاتوس_معلومات` | `rpipe.cli.RemuxCLI.status_info` | دالة |
| `ربيب_كلي_ريموكس_CLI_ستاتوس_هيلث` | `rpipe.cli.RemuxCLI.status_health` | دالة |
| `ربيب_كلي_ريموكس_CLI_شغّل` | `rpipe.cli.RemuxCLI.run` | دالة |
| `ربيب_كلي_ريموكس_CLI_كلينت_باتش` | `rpipe.cli.RemuxCLI.client_batch` | دالة |
| `ربيب_كلي_ريموكس_CLI_كلينت_شغّل` | `rpipe.cli.RemuxCLI.client_run` | دالة |
| `ربيب_كلي_مين` | `rpipe.cli.main` | دالة |
| `ربيب_كلينت_سيسيون_شغّل_نتيجة` | `rpipe.client_session.RunResult` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون` | `rpipe.client_session.ClientSession` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_أغلق` | `rpipe.client_session.ClientSession.close` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_اسينك_أغلق` | `rpipe.client_session.ClientSession.async_close` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_انتظار_فور_شغّل` | `rpipe.client_session.ClientSession.wait_for_run` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_بومب_ريسبونسيس` | `rpipe.client_session.ClientSession.pump_responses` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_جلب_اكتيف_رونس` | `rpipe.client_session.ClientSession.get_active_runs` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_جلب_نتيجة` | `rpipe.client_session.ClientSession.get_result` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_سيند_ستدين` | `rpipe.client_session.ClientSession.send_stdin` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_شغّل_كوماند` | `rpipe.client_session.ClientSession.run_command` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_ضبط_اوتبوت_رد_نداء` | `rpipe.client_session.ClientSession.set_output_callback` | دالة |
| `ربيب_كلينت_سيسيون_كلينت_سيسيون_كانسيل_كوماند` | `rpipe.client_session.ClientSession.cancel_command` | دالة |
| `ربيب_كلينت_مين` | `rpipe.client.main` | دالة |
| `ربيب_كوماند_بارسير_بارس_خطأ` | `rpipe.command_parser.ParseError` | دالة |
| `ربيب_كوماند_بارسير_بارسيد_كوماند` | `rpipe.command_parser.ParsedCommand` | دالة |
| `ربيب_كوماند_بارسير_كوماند_بارسير` | `rpipe.command_parser.CommandParser` | دالة |
| `ربيب_كوماند_بارسير_كوماند_بارسير_بارس` | `rpipe.command_parser.CommandParser.parse` | دالة |
| `ربيب_كوماند_بارسير_ونسوبورتيد_سينتاكس_خطأ` | `rpipe.command_parser.UnsupportedSyntaxError` | دالة |
| `ربيب_كونيكتيون_ماناجير_إعادة_محاولة_إعداد` | `rpipe.connection_manager.RetryConfig` | دالة |
| `ربيب_كونيكتيون_ماناجير_سيركويت_بريكير` | `rpipe.connection_manager.CircuitBreaker` | دالة |
| `ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_إعداد` | `rpipe.connection_manager.CircuitBreakerConfig` | دالة |
| `ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_جلب_حالة` | `rpipe.connection_manager.CircuitBreaker.get_state` | دالة |
| `ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_ريكورد_سوكسيس` | `rpipe.connection_manager.CircuitBreaker.record_success` | دالة |
| `ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_ريكورد_فيلور` | `rpipe.connection_manager.CircuitBreaker.record_failure` | دالة |
| `ربيب_كونيكتيون_ماناجير_سيركويت_بريكير_شاولد_محاولة` | `rpipe.connection_manager.CircuitBreaker.should_attempt` | دالة |
| `ربيب_كونيكتيون_ماناجير_سيركويت_حالة` | `rpipe.connection_manager.CircuitState` | دالة |
| `ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير` | `rpipe.connection_manager.ConnectionManager` | دالة |
| `ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_جلب_سيركويت_بريكير` | `rpipe.connection_manager.ConnectionManager.get_circuit_breaker` | دالة |
| `ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_جلب_هوست_ستاتوس` | `rpipe.connection_manager.ConnectionManager.get_host_status` | دالة |
| `ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ريسيت_كل` | `rpipe.connection_manager.ConnectionManager.reset_all` | دالة |
| `ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ريسيت_هوست` | `rpipe.connection_manager.ConnectionManager.reset_host` | دالة |
| `ربيب_كونيكتيون_ماناجير_كونيكتيون_ماناجير_يكسيكوت_ويث_إعادة_محاولة` | `rpipe.connection_manager.ConnectionManager.execute_with_retry` | دالة |
| `ربيب_معدل_ليميتير_معدل_حد_إعداد` | `rpipe.rate_limiter.RateLimitConfig` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير` | `rpipe.rate_limiter.RateLimiter` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير_تري_اكوير` | `rpipe.rate_limiter.RateLimiter.try_acquire` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير_جلب_ستاتوس` | `rpipe.rate_limiter.RateLimiter.get_status` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير_جلب_كل_كلينتس` | `rpipe.rate_limiter.RateLimiter.get_all_clients` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير_ريسيت_كل` | `rpipe.rate_limiter.RateLimiter.reset_all` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير_ريسيت_كلينت` | `rpipe.rate_limiter.RateLimiter.reset_client` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير_ضبط_ينفورك` | `rpipe.rate_limiter.RateLimiter.set_enforce` | دالة |
| `ربيب_معدل_ليميتير_معدل_ليميتير_هل_الويد` | `rpipe.rate_limiter.RateLimiter.is_allowed` | دالة |
| `ربيب_يكسيكوتيون_فاليدات_كود` | `rpipe.execution.validate_cwd` | دالة |
| `ربيب_يكسيكوتيون_فاليدات_كوماند_يكسيكوتيون` | `rpipe.execution.validate_command_execution` | دالة |
| `ربيب_يكسيكوتيون_فاليدات_ينف` | `rpipe.execution.validate_env` | دالة |
| `ربيب_يكسيكوتيون_كوماند_يكسيكوتيون_خطأ` | `rpipe.execution.CommandExecutionError` | دالة |
| `ربيب_بروتوكول_TYPE_ERROR` | `rpipe.protocol.TYPE_ERROR` | ثابت |
| `ربيب_بروتوكول_TYPE_EXIT` | `rpipe.protocol.TYPE_EXIT` | ثابت |
| `ربيب_بروتوكول_TYPE_META` | `rpipe.protocol.TYPE_META` | ثابت |
| `ربيب_بروتوكول_TYPE_RUN_REQ` | `rpipe.protocol.TYPE_RUN_REQ` | ثابت |
| `ربيب_بروتوكول_TYPE_STDIN` | `rpipe.protocol.TYPE_STDIN` | ثابت |
| `ربيب_بروتوكول_TYPE_ستداوت` | `rpipe.protocol.TYPE_STDOUT` | ثابت |
| `ربيب_بروتوكول_TYPE_ستدير` | `rpipe.protocol.TYPE_STDERR` | ثابت |
| `ربيب_بروتوكول_TYPE_كانسيل` | `rpipe.protocol.TYPE_CANCEL` | ثابت |
| `ربيب_دايمون_TYPE_ERROR` | `rpipe.daemon.TYPE_ERROR` | ثابت |
| `ربيب_دايمون_TYPE_EXIT` | `rpipe.daemon.TYPE_EXIT` | ثابت |
| `ربيب_دايمون_TYPE_META` | `rpipe.daemon.TYPE_META` | ثابت |
| `ربيب_دايمون_TYPE_RUN_REQ` | `rpipe.daemon.TYPE_RUN_REQ` | ثابت |
| `ربيب_دايمون_TYPE_STDIN` | `rpipe.daemon.TYPE_STDIN` | ثابت |
| `ربيب_دايمون_TYPE_ستداوت` | `rpipe.daemon.TYPE_STDOUT` | ثابت |
| `ربيب_دايمون_TYPE_ستدير` | `rpipe.daemon.TYPE_STDERR` | ثابت |
| `ربيب_دايمون_TYPE_كانسيل` | `rpipe.daemon.TYPE_CANCEL` | ثابت |
| `ربيب_كلينت_TYPE_ERROR` | `rpipe.client.TYPE_ERROR` | ثابت |
| `ربيب_كلينت_TYPE_EXIT` | `rpipe.client.TYPE_EXIT` | ثابت |
| `ربيب_كلينت_TYPE_META` | `rpipe.client.TYPE_META` | ثابت |
| `ربيب_كلينت_TYPE_RUN_REQ` | `rpipe.client.TYPE_RUN_REQ` | ثابت |
| `ربيب_كلينت_TYPE_STDIN` | `rpipe.client.TYPE_STDIN` | ثابت |
| `ربيب_كلينت_TYPE_ستداوت` | `rpipe.client.TYPE_STDOUT` | ثابت |
| `ربيب_كلينت_TYPE_ستدير` | `rpipe.client.TYPE_STDERR` | ثابت |
| `ربيب_كلينت_TYPE_كانسيل` | `rpipe.client.TYPE_CANCEL` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_ERROR` | `rpipe.client_session.TYPE_ERROR` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_EXIT` | `rpipe.client_session.TYPE_EXIT` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_META` | `rpipe.client_session.TYPE_META` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_RUN_REQ` | `rpipe.client_session.TYPE_RUN_REQ` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_STDIN` | `rpipe.client_session.TYPE_STDIN` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_ستداوت` | `rpipe.client_session.TYPE_STDOUT` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_ستدير` | `rpipe.client_session.TYPE_STDERR` | ثابت |
| `ربيب_كلينت_سيسيون_TYPE_كانسيل` | `rpipe.client_session.TYPE_CANCEL` | ثابت |
