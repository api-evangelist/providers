---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 125
  human_in_the_loop: 2
  name: Apify Agentic Access
  operation_count: 226
  slug: apify-agentic-access
  summary_line: 226 operations · 125 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Monitor and manage Actor run executions.
  name: Apify Actor Runs API
  slug: apify-actor-runs-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Manage and run Apify Actors.
  name: Apify Actors API
  slug: apify-actors-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Manage structured data storage from Actor runs.
  name: Apify Datasets API
  slug: apify-datasets-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Manage persistent key-value storage.
  name: Apify Key-Value Stores API
  slug: apify-key-value-stores-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Manage URL queues for web crawling.
  name: Apify Request Queues API
  slug: apify-request-queues-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: User and account management.
  name: Apify Users API
  slug: apify-users-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: The API endpoints described in this section enable you to manage, and delete Apify Actor builds. Note that if any returned build object contains usage in dollars, your effective unit pricing at the ti
  name: Apify Actor builds API
  slug: apify-actor-builds-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 4
  description: 'The API endpoints described in this section enable you to create, manage, delete, and run Apify Actor tasks. For more information, see the Actor tasks documentation. :::note For all the API endpoints '
  name: Apify Actor tasks API
  slug: apify-actor-tasks-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints in this section allow you to manage your Apify Actors builds.
  name: Apify Actors/Actor builds API
  slug: apify-actors-actor-builds-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints in this section allow you to manage your Apify Actors runs. Some API endpoints return run objects. If a run object includes usage costs in dollars, note that these values are calcula
  name: Apify Actors/Actor runs API
  slug: apify-actors-actor-runs-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints in this section allow you to manage your Apify Actors versions. - The version object contains the source code of a specific version of an Actor. - The `sourceType` property indicates
  name: Apify Actors/Actor versions API
  slug: apify-actors-actor-versions-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoint in this section allows you to get a list of webhooks of a specific Actor.
  name: Apify Actors/Webhook collection API
  slug: apify-actors-webhook-collection-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor run's default dataset without the need to resolve the dataset ID first. Subset of functionality descr
  name: Apify Default dataset API
  slug: apify-default-dataset-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor run's default key-value store without the need to resolve the key-value store ID first. Subset of fun
  name: Apify Default key-value store API
  slug: apify-default-key-value-store-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor run's default request queue without the need to resolve the request queue ID first. Subset of functio
  name: Apify Default request queue API
  slug: apify-default-request-queue-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is a convenience endpoint that aborts the Actor''s last run. Same as of functionality described in: Abort run'
  name: Apify Last Actor run's abort API
  slug: apify-last-actor-run-s-abort-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor's last run's default dataset without the need to resolve the dataset ID first. Subset of functionalit
  name: Apify Last Actor run's default dataset API
  slug: apify-last-actor-run-s-default-dataset-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor's last run's default key-value store without the need to resolve the key-value store ID first. Subset
  name: Apify Last Actor run's default key-value store API
  slug: apify-last-actor-run-s-default-key-value-store-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoints described in this section are convenience endpoints that provide access to Actor''s last run''s default request queue without the need to resolve the request queue ID first. Subset of '
  name: Apify Last Actor run's default request queue API
  slug: apify-last-actor-run-s-default-request-queue-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is convenience endpoint that provides access to last Actor run''s log. Same as of functionality described in: Logs'
  name: Apify Last Actor run's log API
  slug: apify-last-actor-run-s-log-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is a convenience endpoint that metamorphs the Actor''s last run into a run of another Actor. Same as of functionality described in: Metamorph run'
  name: Apify Last Actor run's metamorph API
  slug: apify-last-actor-run-s-metamorph-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is a convenience endpoint that reboots the Actor''s last run. Same as of functionality described in: Reboot run'
  name: Apify Last Actor run's reboot API
  slug: apify-last-actor-run-s-reboot-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is a convenience endpoint that aborts the Actor task''s last run. Same as of functionality described in: Abort run'
  name: Apify Last Actor task run's abort API
  slug: apify-last-actor-task-run-s-abort-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor task's last run's default dataset without the need to resolve the dataset ID first. Subset of functio
  name: Apify Last Actor task run's default dataset API
  slug: apify-last-actor-task-run-s-default-dataset-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor task's last run's default key-value store without the need to resolve the key-value store ID first. S
  name: Apify Last Actor task run's default key-value store API
  slug: apify-last-actor-task-run-s-default-key-value-store-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section are convenience endpoints that provide access to Actor task's last run's default request queue without the need to resolve the request queue ID first. Subse
  name: Apify Last Actor task run's default request queue API
  slug: apify-last-actor-task-run-s-default-request-queue-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is convenience endpoint that provides access to last Actor task run''s log. Same as of functionality described in: Logs'
  name: Apify Last Actor task run's log API
  slug: apify-last-actor-task-run-s-log-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is a convenience endpoint that metamorphs the Actor task''s last run into a run of another Actor. Same as of functionality described in: Metamorph run'
  name: Apify Last Actor task run's metamorph API
  slug: apify-last-actor-task-run-s-metamorph-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoint described in this section is a convenience endpoint that reboots the Actor task''s last run. Same as of functionality described in: Reboot run'
  name: Apify Last Actor task run's reboot API
  slug: apify-last-actor-task-run-s-reboot-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: 'The API endpoints described in this section are used the download the logs generated by Actor builds and runs. Note that only the trailing 5M characters of the log are stored, the rest is discarded. :'
  name: Apify Logs API
  slug: apify-logs-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: This section describes API endpoints for managing schedules. Schedules are used to automatically start your Actors at certain times. Each schedule can be associated with a number of Actors and Actor t
  name: Apify Schedules API
  slug: apify-schedules-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: This section describes API endpoints to manage Datasets. Dataset is a storage for structured data, where each record stored has the same attributes, such as online store products or real estate offers
  name: Apify Storage/Datasets API
  slug: apify-storage-datasets-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: This section describes API endpoints to manage Key-value stores. Key-value store is a simple storage for saving and reading data records or files. Each data record is represented by a unique key and a
  name: Apify Storage/Key-value stores API
  slug: apify-storage-key-value-stores-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: This section describes API endpoints to create, manage, and delete request queues. Request queue is a storage for a queue of HTTP URLs to crawl, which is typically used for deep crawling of websites w
  name: Apify Storage/Request queues API
  slug: apify-storage-request-queues-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: This section describes API endpoints to create, manage, and delete requests within request queues. Request queue is a storage for a queue of HTTP URLs to crawl, which is typically used for deep crawli
  name: Apify Storage/Request queues/Requests API
  slug: apify-storage-request-queues-requests-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: This section describes API endpoints to create, manage, and delete request locks within request queues. Request queue is a storage for a queue of HTTP URLs to crawl, which is typically used for deep c
  name: Apify Storage/Request queues/Requests locks API
  slug: apify-storage-request-queues-requests-locks-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: Apify Store is home to thousands of public Actors available to the Apify community. The API endpoints described in this section are used to retrieve these Actors. :::note These endpoints do not requir
  name: Apify Store API
  slug: apify-store-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: The API endpoints described in this section let you test your proxy connection. For details, see the Apify Proxy.
  name: Apify Tools API
  slug: apify-tools-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  description: The API endpoints described in this section provide utility tools for encoding and decoding data.
  name: Apify Tools/Encoding API
  slug: apify-tools-encoding-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 2
  description: The API endpoints described in this section return your account's usage for the current monthly cycle and let you view and update your account limits. For details, see the Limits.
  name: Apify Users/Usage API
  slug: apify-users-usage-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: This section describes API endpoints to get webhook dispatches.
  name: Apify Webhooks/Webhook dispatches API
  slug: apify-webhooks-webhook-dispatches-api
- baseURL: https://api.apify.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'This section describes API endpoints to manage webhooks. Webhooks provide an easy and reliable way to configure the Apify platform to carry out an action (e.g. a HTTP request to another service) when '
  name: Apify Webhooks/Webhooks API
  slug: apify-webhooks-webhooks-api
artifact_total: 163
asyncapis:
- description: ''
  name: Apify Webhooks
  slug: apify-webhooks
collections:
- collection_type: postman
  name: Apify Actor Runs API
  slug: postman-apify-actor-runs-api
- collection_type: postman
  name: Apify Actor Runs Actors API
  slug: postman-apify-actors-api
- collection_type: postman
  name: Apify Actor Runs Datasets API
  slug: postman-apify-datasets-api
- collection_type: postman
  name: Apify Actor Runs Key-Value Stores API
  slug: postman-apify-key-value-stores-api
- collection_type: postman
  name: Apify Actor Runs Request Queues API
  slug: postman-apify-request-queues-api
- collection_type: postman
  name: Apify Actor Runs Users API
  slug: postman-apify-users-api
- collection_type: open
  name: Apify Actor Runs API
  slug: open-apify-actor-runs-api
- collection_type: open
  name: Apify Actor Runs Actors API
  slug: open-apify-actors-api
- collection_type: open
  name: Apify Actor Runs Datasets API
  slug: open-apify-datasets-api
- collection_type: open
  name: Apify Actor Runs Key-Value Stores API
  slug: open-apify-key-value-stores-api
- collection_type: open
  name: Apify Actor Runs Request Queues API
  slug: open-apify-request-queues-api
- collection_type: open
  name: Apify Actor Runs Users API
  slug: open-apify-users-api
common:
- group: design
  href: https://artifacts.apis.io/apify/rules/apify-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apify-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apify/rules/apify-rules.yml
  title: ''
  type: Spectral
  url: rules/apify-rules.yml
- group: design
  href: https://artifacts.apis.io/apify/rules/apify-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apify-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apify/rules/apify-apify-docs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apify-apify-docs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apify/vocabulary/apify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apify/asyncapi/apify-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apify-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apify/data-model/apify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apify-data-model.yml
- group: build
  href: https://artifacts.apis.io/apify/cli/apify-cli.yml
  title: ''
  type: CLI
  url: cli/apify-cli.yml
- group: operate
  href: https://artifacts.apis.io/apify/changelog/apify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apify-changelog.yml
- group: design
  href: https://artifacts.apis.io/apify/conventions/apify-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apify-conventions.yml
- group: design
  href: https://artifacts.apis.io/apify/conventions/apify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apify-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.apify.com/security/vulnerability-disclosure
- group: design
  href: https://artifacts.apis.io/apify/errors/apify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apify/conformance/apify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apify/llms/apify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apify-llms.txt
- group: agent
  href: https://artifacts.apis.io/apify/well-known/apify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apify-well-known.yml
- group: other
  href: https://artifacts.apis.io/apify/hosts/apify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apify-hosts.yml
- group: build
  href: https://artifacts.apis.io/apify/integrations/apify-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apify/vendors/apify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apify-vendors.yml
- group: build
  href: https://artifacts.apis.io/apify/packages/apify-packages.yml
  title: ''
  type: Packages
  url: packages/apify-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.apify.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apify.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apify.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://apify.com/ideas/categories/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.apify.com`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apify.com/api
- group: commercial
  href: https://artifacts.apis.io/apify/plans/apify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apify/rate-limits/apify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apify/finops/apify-finops.yml
  title: ''
  type: FinOps
  url: finops/apify-finops.yml
- group: other
  href: https://artifacts.apis.io/apify/vendor-facets/apify-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/apify-vendor-facets.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apify/overview
- group: agent
  href: https://artifacts.apis.io/apify/agentic-access/apify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apify/security/apify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apify/security/apify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apify/authentication/apify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apify-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apify
- group: company
  title: ''
  type: Website
  url: https://apify.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apify.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apify.com/api/v2/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://apify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.apify.com
- group: start
  title: ''
  type: Signup
  url: https://console.apify.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://console.apify.com/sign-in
- group: learn
  title: ''
  type: Academy
  url: https://docs.apify.com/academy
- group: operate
  title: ''
  type: Support
  url: https://help.apify.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apify
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/apify-cli
- group: build
  title: ''
  type: Integrations
  url: https://apify.com/integrations
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/apify/apify-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/agent-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.apify.com/llms.txt
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/apify/apify-docs/blob/316b3fdb2727d974bbc60c6cf479156f7bbebd17/.spectral.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/awesome-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-deepseek-harness-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/mcpc
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-hermes-agent-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-claude-code-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-github-copilot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-grok-build-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-qoder-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-opencode-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-kimi-code-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-devin-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-factory-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-zcode-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/apify-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/crawlee
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apify/shepherd
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apify.com/.well-known/agent-skills/index.json
created: '2026-03-26'
description: Apify is a full-stack web scraping and browser automation platform that enables developers to build, run, and scale web scrapers, crawlers, and data extraction tools using a cloud-based infrastructure with built-in proxy management, scheduling, and storage. The platform hosts thousands of ready-made Actors for scraping social media, search engines, maps, e-commerce sites, and more.
examples:
- key_count: 5
  name: Apify Actor Example
  slug: apify-actor-example
- key_count: 3
  name: Apify Dataset Example
  slug: apify-dataset-example
- key_count: 2
  name: Apify Key Value Store Example
  slug: apify-key-value-store-example
- key_count: 6
  name: Apify Run Example
  slug: apify-run-example
features:
- description: Store of thousands of pre-built web scrapers and automation tools ready to run with zero configuration.
  name: Actors Marketplace
- description: Run Actors on Apify's scalable cloud infrastructure with built-in proxy rotation, scheduling, and storage.
  name: Cloud Infrastructure
- description: Structured storage for Actor output with multi-format export (JSON, CSV, XML, XLSX, etc.).
  name: Datasets
- description: Persistent key-value storage for arbitrary data including files, screenshots, and configuration.
  name: Key-Value Stores
- description: URL queue management for large-scale distributed web crawling.
  name: Request Queues
- description: Built-in datacenter and residential proxy pools with automatic rotation.
  name: Proxy Management
- description: Schedule Actors to run automatically on cron schedules.
  name: Scheduled Runs
- description: Apify MCP server enabling AI agents to use thousands of web scraping and automation tools.
  name: MCP Server
finops:
- has_sources: false
  method: generated
  name: Apify Finops
  primary_unit: request
  service_category: API
  slug: apify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apify.png
integrations:
- description: Open-source web crawling library for Node.js and Python built by Apify.
  name: Crawlee
- description: Zapier integration for connecting Apify Actors with 5000+ apps.
  name: Zapier
- description: No-code automation platform integration for Apify.
  name: Make (Integromat)
- description: LangChain integration for using Apify data loaders in AI applications.
  name: LangChain
json_schemas:
- name: AccountLimitsResponse
  property_count: 1
  slug: apify-account-limits-response
- name: Actor
  property_count: 5
  slug: apify-actor
- name: AddRequestResponse
  property_count: 1
  slug: apify-add-request-response
- name: BatchAddResponse
  property_count: 1
  slug: apify-batch-add-response
- name: BatchDeleteResponse
  property_count: 1
  slug: apify-batch-delete-response
- name: BrowserInfoResponse
  property_count: 6
  slug: apify-browser-info-response
- name: BuildResponse
  property_count: 1
  slug: apify-build-response
- name: CreateOrUpdateScheduleRequest
  property_count: 9
  slug: apify-create-or-update-schedule-request
- name: CreateTaskRequest
  property_count: 8
  slug: apify-create-task-request
- name: CreateVersionRequest
  property_count: 9
  slug: apify-create-version-request
- name: CreateWebhookRequest
  property_count: 11
  slug: apify-create-webhook-request
- name: DatasetResponse
  property_count: 1
  slug: apify-dataset-response
- name: Dataset
  property_count: 3
  slug: apify-dataset
- name: DatasetStatisticsResponse
  property_count: 1
  slug: apify-dataset-statistics-response
- name: DecodeAndVerifyRequest
  property_count: 1
  slug: apify-decode-and-verify-request
- name: DecodeAndVerifyResponse
  property_count: 1
  slug: apify-decode-and-verify-response
- name: EncodeAndSignResponse
  property_count: 1
  slug: apify-encode-and-sign-response
- name: EnvVarRequest
  property_count: 3
  slug: apify-env-var-request
- name: KeyValueStoreResponse
  property_count: 1
  slug: apify-key-value-store-response
- name: KeyValueStore
  property_count: 2
  slug: apify-key-value-store
- name: ListOfBuildsResponse
  property_count: 1
  slug: apify-list-of-builds-response
- name: ListOfDatasetsResponse
  property_count: 1
  slug: apify-list-of-datasets-response
- name: ListOfEnvVarsResponse
  property_count: 1
  slug: apify-list-of-env-vars-response
- name: ListOfKeyValueStoresResponse
  property_count: 1
  slug: apify-list-of-key-value-stores-response
- name: ListOfKeysResponse
  property_count: 1
  slug: apify-list-of-keys-response
- name: ListOfRequestQueuesResponse
  property_count: 1
  slug: apify-list-of-request-queues-response
- name: ListOfRequestsResponse
  property_count: 1
  slug: apify-list-of-requests-response
- name: ListOfRunsResponse
  property_count: 1
  slug: apify-list-of-runs-response
- name: ListOfSchedulesResponse
  property_count: 1
  slug: apify-list-of-schedules-response
- name: ListOfStoreActorsResponse
  property_count: 1
  slug: apify-list-of-store-actors-response
- name: ListOfVersionsResponse
  property_count: 1
  slug: apify-list-of-versions-response
- name: ListOfWebhookDispatchesResponse
  property_count: 1
  slug: apify-list-of-webhook-dispatches-response
- name: ListOfWebhooksResponse
  property_count: 1
  slug: apify-list-of-webhooks-response
- name: LockedRequestQueueHeadResponse
  property_count: 1
  slug: apify-locked-request-queue-head-response
- name: MonthlyUsageResponse
  property_count: 1
  slug: apify-monthly-usage-response
- name: ProlongRequestLockResponse
  property_count: 1
  slug: apify-prolong-request-lock-response
- name: PutItemsRequest
  property_count: 0
  slug: apify-put-items-request
- name: PutRecordRequest
  property_count: 0
  slug: apify-put-record-request
- name: RecordResponse
  property_count: 0
  slug: apify-record-response
- name: RequestQueueHeadResponse
  property_count: 1
  slug: apify-request-queue-head-response
- name: RequestQueueList
  property_count: 1
  slug: apify-request-queue-list
- name: RequestQueueResponse
  property_count: 1
  slug: apify-request-queue-response
- name: RequestResponse
  property_count: 1
  slug: apify-request-response
- name: RequestWithoutId
  property_count: 11
  slug: apify-request-without-id
- name: RunListItem
  property_count: 15
  slug: apify-run-list-item
- name: RunResponse
  property_count: 1
  slug: apify-run-response
- name: Run
  property_count: 6
  slug: apify-run
- name: ScheduleLogResponse
  property_count: 1
  slug: apify-schedule-log-response
- name: ScheduleResponse
  property_count: 1
  slug: apify-schedule-response
- name: Task
  property_count: 17
  slug: apify-task
- name: UnlockRequestsResponse
  property_count: 1
  slug: apify-unlock-requests-response
- name: UpdateDatasetRequest
  property_count: 2
  slug: apify-update-dataset-request
- name: UpdateKeyValueStoreRequest
  property_count: 2
  slug: apify-update-key-value-store-request
- name: UpdateLimitsRequest
  property_count: 2
  slug: apify-update-limits-request
- name: UpdateRequestQueueRequest
  property_count: 2
  slug: apify-update-request-queue-request
- name: UpdateRequestResponse
  property_count: 1
  slug: apify-update-request-response
- name: UpdateTaskRequest
  property_count: 8
  slug: apify-update-task-request
- name: UpdateVersionRequest
  property_count: 9
  slug: apify-update-version-request
- name: UpdateWebhookRequest
  property_count: 10
  slug: apify-update-webhook-request
- name: User
  property_count: 1
  slug: apify-user
- name: VersionResponse
  property_count: 1
  slug: apify-version-response
- name: WebhookDispatchResponse
  property_count: 1
  slug: apify-webhook-dispatch-response
- name: WebhookResource
  property_count: 16
  slug: apify-webhook-resource
- name: WebhookResponse
  property_count: 1
  slug: apify-webhook-response
json_structures:
- name: Apify Actor Structure
  property_count: 5
  slug: apify-actor-structure
- name: Apify Dataset Structure
  property_count: 3
  slug: apify-dataset-structure
- name: Apify Key Value Store Structure
  property_count: 2
  slug: apify-key-value-store-structure
- name: Apify Run Structure
  property_count: 6
  slug: apify-run-structure
jsonld:
- class_count: 7
  name: Apify Context
  property_count: 6
  slug: apify-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.apify.com over HTTP.
  name: Apify MCP Server
  slug: apify
modified: '2026-05-19'
name: Apify
nav: Providers
network: true
overview: 'Apify publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Actor Runs API, Actors API, Datasets API, and 39 more. Tagged areas include Actors, Browser Automation, Crawling, Data Aggregation, and Data Extraction.


  The Apify catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Apify''s developer surface includes CLI, changelog, API reference, authentication, documentation, getting-started guide, pricing, and 66 more developer resources.'
plans:
- name: Apify Plans Pricing
  plan_count: 3
  slug: apify-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Apify Rate Limits
  slug: apify-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Apify — apify docs rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: apify-apify-docs-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apify-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Apify API Rules
  rule_count: 72
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 25
  slug: apify-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Apify API Rules
  rule_count: 20
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 14
  slug: apify-spectral-rules
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 66.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.06
  coverage:
    artifact_dirs: 44
    catalog_earned: 78.5
    catalog_earned_first_party: 12.0
    catalog_gap: 36.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 37.9
    contract_quality: 76.3
    developer_ergonomics: 75.0
    discoverability: 81.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 86.0
      total: 43
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/apify/apify-2026-06-20T172249.png
security:
- kind: authentication
  name: Apify Authentication
  slug: apify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apify Domain Security
  slug: apify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Apify Vulnerability Disclosure
  slug: apify-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: apify-actor-development
  slug: apify-actor-development
- name: apify-actorization
  slug: apify-actorization
- name: apify-generate-output-schema
  slug: apify-generate-output-schema
- name: apify-sdk-integration
  slug: apify-sdk-integration
- name: apify-ultimate-scraper
  slug: apify-ultimate-scraper
slug: apify
tags:
- Actors
- Browser Automation
- Crawling
- Data Aggregation
- Data Extraction
- Web Scraping
use_cases:
- description: Extract structured data from websites for LLM training datasets, RAG pipelines, and AI applications.
  name: AI Training Data Collection
- description: Scrape product prices, availability, and reviews from e-commerce websites for competitive intelligence.
  name: E-commerce Price Monitoring
- description: Extract posts, profiles, and engagement data from social media platforms.
  name: Social Media Data Extraction
- description: Scrape search engine results, SERP data, and web listings for SEO and market research.
  name: Search Engine Data
- description: Extract business data from directories, LinkedIn, and other professional platforms.
  name: Lead Generation
website: https://apify.com
---
