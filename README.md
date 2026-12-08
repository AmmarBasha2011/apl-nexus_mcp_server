# مكتبة nexus_mcp_server للغة APL

مكتبة nexus_mcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nexus_mcp`.

## التثبيت

```
عمار مكتبة تحميل nexus_mcp_server
```

أو من داخل مشروعك:

```apl
استورد nexus_mcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nexus_mcp`، فلازم تكون متسطبة:

```
pip install nexus-mcp-server
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 33، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيكسوس_مكب_اوث_نيكسوس_كونيكتيون_بارامس` | `nexus_mcp.auth.NexusConnectionParams` | دالة |
| `نيكسوس_مكب_اوث_نيكسوس_كونيكتيون_بارامس_إلى_كريدينتيالس` | `nexus_mcp.auth.NexusConnectionParams.to_credentials` | دالة |
| `نيكسوس_مكب_اوث_نيكسوس_كونيكتيون_بارامس_إنشاء_كلينت` | `nexus_mcp.auth.NexusConnectionParams.create_client` | دالة |
| `نيكسوس_مكب_تولس_يمبليمينتاتيونس_جلب_بيثون_فيرسيونس_يمبل` | `nexus_mcp.tools.implementations.get_python_versions_impl` | دالة |
| `نيكسوس_مكب_تولس_يمبليمينتاتيونس_جلب_دوكير_تاجس_يمبل` | `nexus_mcp.tools.implementations.get_docker_tags_impl` | دالة |
| `نيكسوس_مكب_تولس_يمبليمينتاتيونس_جلب_مافين_فيرسيونس_يمبل` | `nexus_mcp.tools.implementations.get_maven_versions_impl` | دالة |
| `نيكسوس_مكب_تولس_يمبليمينتاتيونس_سيرتش_بيثون_باكاج_يمبل` | `nexus_mcp.tools.implementations.search_python_package_impl` | دالة |
| `نيكسوس_مكب_تولس_يمبليمينتاتيونس_سيرتش_مافين_ارتيفاكت_يمبل` | `nexus_mcp.tools.implementations.search_maven_artifact_impl` | دالة |
| `نيكسوس_مكب_تولس_يمبليمينتاتيونس_قائمة_دوكير_يماجيس_يمبل` | `nexus_mcp.tools.implementations.list_docker_images_impl` | دالة |
| `نيكسوس_مكب_ديبيندينسيس_جلب_نيكسوس_كريدينتيالس` | `nexus_mcp.dependencies.get_nexus_credentials` | دالة |
| `نيكسوس_مكب_ديبيندينسيس_ميسينج_كريدينتيالس_خطأ` | `nexus_mcp.dependencies.MissingCredentialsError` | دالة |
| `نيكسوس_مكب_ديبيندينسيس_ينفاليد_كريدينتيالس_خطأ` | `nexus_mcp.dependencies.InvalidCredentialsError` | دالة |
| `نيكسوس_مكب_سيرفير_جلب_بيثون_فيرسيونس` | `nexus_mcp.server.get_python_versions` | دالة |
| `نيكسوس_مكب_سيرفير_جلب_دوكير_تاجس` | `nexus_mcp.server.get_docker_tags` | دالة |
| `نيكسوس_مكب_سيرفير_جلب_مافين_فيرسيونس` | `nexus_mcp.server.get_maven_versions` | دالة |
| `نيكسوس_مكب_سيرفير_سيرتش_بيثون_باكاج` | `nexus_mcp.server.search_python_package` | دالة |
| `نيكسوس_مكب_سيرفير_سيرتش_مافين_ارتيفاكت` | `nexus_mcp.server.search_maven_artifact` | دالة |
| `نيكسوس_مكب_سيرفير_شغّل_سيرفير` | `nexus_mcp.server.run_server` | دالة |
| `نيكسوس_مكب_سيرفير_قائمة_دوكير_يماجيس` | `nexus_mcp.server.list_docker_images` | دالة |
| `نيكسوس_مكب_سيرفير_هيلث_تشيك` | `nexus_mcp.server.health_check` | دالة |
| `نيكسوس_مكب_مين` | `nexus_mcp.main` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_سيرتش_ريسبونس` | `nexus_mcp.nexus_client.SearchResponse` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_سيرتش_نتيجة` | `nexus_mcp.nexus_client.SearchResult` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_اوث_خطأ` | `nexus_mcp.nexus_client.NexusAuthError` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_خطأ` | `nexus_mcp.nexus_client.NexusError` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كريدينتيالس` | `nexus_mcp.nexus_client.NexusCredentials` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كريدينتيالس_فاليدات_ورل` | `nexus_mcp.nexus_client.NexusCredentials.validate_url` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت` | `nexus_mcp.nexus_client.NexusClient` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_جلب_كومبونينتس` | `nexus_mcp.nexus_client.NexusClient.get_components` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_سيرتش` | `nexus_mcp.nexus_client.NexusClient.search` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_سيرتش_كل` | `nexus_mcp.nexus_client.NexusClient.search_all` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كونيكتيون_خطأ` | `nexus_mcp.nexus_client.NexusConnectionError` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_نوت_فاوند_خطأ` | `nexus_mcp.nexus_client.NexusNotFoundError` | دالة |
| `نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_API_BASE` | `nexus_mcp.nexus_client.NexusClient.API_BASE` | ثابت |
