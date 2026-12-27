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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: OpsMill Agentic Access
  operation_count: 34
  slug: opsmill-agentic-access
  summary_line: 34 operations · 10 acting
api_count: 1
apis:
- description: The GraphQL API is Infrahub's primary interface, auto-generated from core and user-defined schema models, supporting branch-aware queries, time-travel (global branch), mutations, and subscriptions. En
  name: Infrahub GraphQL API
  slug: infrahub-graphql-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Artifact API from OpsMill — 2 operation(s) for artifact.
  name: OpsMill Artifact API
  phrasing_intents:
  - id: get_artifact_api_artifact__artifact_id__get
    intent: Get an artifact
    question: How do I fetch a generated artifact by its ID?
  - id: generate_artifact_api_artifact_generate__artifact_definition_id__post
    intent: Generate an artifact from a definition
    question: How do I generate a new artifact from an artifact definition?
  phrasing_ops: 2
  slug: opsmill-artifact-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Auth API from OpsMill — 4 operation(s) for auth.
  name: OpsMill Auth API
  phrasing_intents:
  - id: login_user_api_auth_login_post
    intent: Log in a user with a username and password
    question: How do I log in to the API with my username and password?
  - id: refresh_jwt_token_api_auth_refresh_post
    intent: Refresh a JWT access token
    question: How do I get a new access token when my JWT expires?
  - id: logout_api_auth_logout_post
    intent: Log out the current user
    question: How do I end my session and log out?
  - id: login_ldap_api_auth_ldap_login_post
    intent: Log in a user with LDAP credentials
    question: How do I log in to the API using my LDAP account?
  phrasing_ops: 4
  slug: opsmill-auth-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Config API from OpsMill — 1 operation(s) for config.
  name: OpsMill Config API
  phrasing_intents:
  - id: get_config_api_config_get
    intent: Get the configuration
    question: What configuration is currently loaded?
  phrasing_ops: 1
  slug: opsmill-config-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Diff API from OpsMill — 2 operation(s) for diff.
  name: OpsMill Diff API
  phrasing_intents:
  - id: get_diff_files_api_diff_files_get
    intent: Get files changed between commits
    question: Which files changed between two commits?
  - id: get_diff_artifacts_api_diff_artifacts_get
    intent: Get artifacts changed between commits
    question: Which artifacts changed between two commits?
  phrasing_ops: 2
  slug: opsmill-diff-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The File API from OpsMill — 1 operation(s) for file.
  name: OpsMill File API
  phrasing_intents:
  - id: get_file_api_file__repository_id___file_path__get
    intent: Get a file from a git repository
    question: How do I read a file from a git repository at a specific commit?
  phrasing_ops: 1
  slug: opsmill-file-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Info API from OpsMill — 1 operation(s) for info.
  name: OpsMill Info API
  phrasing_intents:
  - id: get_info_api_info_get
    intent: Get the Info API version and details
    question: Which version of the Info API is running?
  phrasing_ops: 1
  slug: opsmill-info-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Menu API from OpsMill — 1 operation(s) for menu.
  name: OpsMill Menu API
  phrasing_intents:
  - id: get_menu_api_menu_get
    intent: Get the menu
    question: What does the menu look like right now?
  phrasing_ops: 1
  slug: opsmill-menu-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Oidc API from OpsMill — 2 operation(s) for oidc.
  name: OpsMill Oidc API
  phrasing_intents:
  - id: authorize_api_oidc__provider_name__authorize_get
    intent: Start an OIDC login for a provider
    question: How do I send a user to an identity provider's login page?
  - id: token_api_oidc__provider_name__token_get
    intent: Exchange an OIDC authorization code for a token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: opsmill-oidc-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Query API from OpsMill — 1 operation(s) for query.
  name: OpsMill Query API
  phrasing_intents:
  - id: graphql_query_post_api_query__query_id__post
    intent: Run a stored GraphQL query with variables
    question: How do I run a stored GraphQL query with variables?
  - id: graphql_query_get_api_query__query_id__get
    intent: Run a stored GraphQL query
    question: How do I run a stored GraphQL query by its ID?
  phrasing_ops: 2
  slug: opsmill-query-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Schema API from OpsMill — 6 operation(s) for schema.
  name: OpsMill Schema API
  phrasing_intents:
  - id: get_schema_api_schema_get
    intent: Get the full schema
    question: What does the full schema look like?
  - id: get_schema_summary_api_schema_summary_get
    intent: Summarize the schema
    question: Can I get a quick summary of the schema?
  - id: get_schema_by_kind_api_schema__schema_kind__get
    intent: Get a schema kind
    question: What fields does a given schema kind have?
  - id: get_json_schema_by_kind_api_schema_json_schema__schema_kind__get
    intent: Get a JSON Schema for a kind
    question: Can I get the JSON Schema for a schema kind?
  - id: load_schema_api_schema_load_post
    intent: Load schema definitions
    question: How do I load new schema definitions into a branch?
  - id: check_schema_api_schema_check_post
    intent: Check schema definitions
    question: Can I validate schema definitions before loading them?
  phrasing_ops: 6
  slug: opsmill-schema-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Schema.graphql API from OpsMill — 1 operation(s) for schema.graphql.
  name: OpsMill Schema.graphql API
  phrasing_intents:
  - id: get_graphql_schema_schema_graphql_get
    intent: Get the GraphQL schema
    question: Where do I get the GraphQL schema for InfraHub?
  phrasing_ops: 1
  slug: opsmill-schema-graphql-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Storage API from OpsMill — 6 operation(s) for storage.
  name: OpsMill Storage API
  phrasing_intents:
  - id: download_file_object_by_hfid_api_storage_files_by_hfid__kind__get
    intent: Download a file by its HFID
    question: How do I download a file when I only know its human-friendly ID?
  - id: download_file_object_by_storage_id_api_storage_files_by_storage_id__storage_id__get
    intent: Download a file by its storage ID
    question: How do I fetch a file from storage using its storage ID?
  - id: download_file_object_api_storage_files__node_id__get
    intent: Download a file by its UUID
    question: Can I download a file using its UUID?
  - id: get_file_api_storage_object__identifier__get
    intent: Get a file by its storage identifier
    question: How do I look up a file using its storage identifier?
  - id: upload_content_api_storage_upload_content_post
    intent: Upload raw file content
    question: How do I upload raw bytes to storage without a file?
  - id: upload_file_api_storage_upload_file_post
    intent: Upload a file
    question: How do I upload an actual file to storage?
  phrasing_ops: 6
  slug: opsmill-storage-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Telemetry API from OpsMill — 1 operation(s) for telemetry.
  name: OpsMill Telemetry API
  phrasing_intents:
  - id: get_telemetry_snapshots_api_telemetry_snapshots_get
    intent: List telemetry snapshots
    question: Can I see telemetry snapshots from a specific time range?
  phrasing_ops: 1
  slug: opsmill-telemetry-api
- baseURL: https://sandbox.infrahub.app/api
  baseurl_source: declared
  description: The Transform API from OpsMill — 2 operation(s) for transform.
  name: OpsMill Transform API
  phrasing_intents:
  - id: transform_python_api_transform_python__transform_id__get
    intent: Render a Jinja2 template
    question: How do I render a Jinja2 template with a transform?
  - id: transform_jinja2_api_transform_jinja2__transform_id__get
    intent: Render a Jinja2 transform by ID or name
    question: What does a Jinja2 transform produce when I run it by its ID or name in Infrahub?
  phrasing_ops: 2
  slug: opsmill-transform-api
- baseURL: https://sandbox.infrahub.app/graphql
  baseurl_source: declared
  description: The Oauth2 API from OpsMill — 2 operation(s) for oauth2.
  name: OpsMill Oauth2 API
  phrasing_intents:
  - id: authorize_api_oauth2__provider_name__authorize_get
    intent: Start OAuth2 authorization for a provider
    question: How do I begin the OAuth2 login flow for a social provider?
  - id: token_api_oauth2__provider_name__token_get
    intent: Exchange an OAuth2 authorization code for a token
    question: How do I turn an OAuth2 authorization code into a token?
  phrasing_ops: 2
  slug: opsmill-oauth2-api
artifact_total: 39
collections:
- collection_type: open
  name: Infrahub Artifact API
  slug: open-opsmill-artifact-api
- collection_type: open
  name: Infrahub Artifact Auth API
  slug: open-opsmill-auth-api
- collection_type: open
  name: Infrahub Artifact Config API
  slug: open-opsmill-config-api
- collection_type: open
  name: Infrahub Artifact Diff API
  slug: open-opsmill-diff-api
- collection_type: open
  name: Infrahub Artifact File API
  slug: open-opsmill-file-api
- collection_type: open
  name: Infrahub Artifact Info API
  slug: open-opsmill-info-api
- collection_type: open
  name: Infrahub Artifact Menu API
  slug: open-opsmill-menu-api
- collection_type: open
  name: Infrahub Artifact Oauth2 API
  slug: open-opsmill-oauth2-api
- collection_type: open
  name: Infrahub Artifact Oidc API
  slug: open-opsmill-oidc-api
- collection_type: open
  name: Infrahub Artifact Query API
  slug: open-opsmill-query-api
- collection_type: open
  name: Infrahub Artifact Schema API
  slug: open-opsmill-schema-api
- collection_type: open
  name: Infrahub Artifact Schema.graphql API
  slug: open-opsmill-schema-graphql-api
- collection_type: open
  name: Infrahub Artifact Storage API
  slug: open-opsmill-storage-api
- collection_type: open
  name: Infrahub Artifact Telemetry API
  slug: open-opsmill-telemetry-api
- collection_type: open
  name: Infrahub Artifact Transform API
  slug: open-opsmill-transform-api
common:
- group: commercial
  href: https://artifacts.apis.io/opsmill/plans/opsmill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opsmill-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://opsmill.com/feed/
- group: agent
  href: https://artifacts.apis.io/opsmill/agentic-access/opsmill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opsmill-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opsmill/security/opsmill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opsmill-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opsmill/authentication/opsmill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opsmill-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://opsmill.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.infrahub.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infrahub.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.infrahub.app/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infrahub.app/overview/quickstart
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.infrahub.app
- group: company
  title: ''
  type: Blog
  url: https://opsmill.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/opsmill
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opsmill
- group: commercial
  title: ''
  type: Pricing
  url: https://opsmill.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://opsmill.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opsmill.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opsmill.com/legal/
- group: build
  href: https://artifacts.apis.io/opsmill/packages/opsmill-packages.yml
  title: ''
  type: Packages
  url: packages/opsmill-packages.yml
- group: build
  href: https://artifacts.apis.io/opsmill/packages/opsmill-packages.yml
  title: ''
  type: SDKs
  url: packages/opsmill-packages.yml
- group: build
  href: https://artifacts.apis.io/opsmill/cli/opsmill-cli.yml
  title: ''
  type: CLI
  url: cli/opsmill-cli.yml
- group: agent
  href: https://artifacts.apis.io/opsmill/mcp/opsmill-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opsmill-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opsmill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/opsmill/llms/opsmill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opsmill-llms.txt
- group: design
  href: https://artifacts.apis.io/opsmill/conventions/opsmill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opsmill-conventions.yml
- group: design
  href: https://artifacts.apis.io/opsmill/errors/opsmill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opsmill-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opsmill/lifecycle/opsmill-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opsmill-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/opsmill/changelog/opsmill-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opsmill-changelog.yml
- group: design
  href: https://artifacts.apis.io/opsmill/conformance/opsmill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opsmill-conformance.yml
- group: design
  href: https://artifacts.apis.io/opsmill/data-model/opsmill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opsmill-data-model.yml
- group: other
  href: https://artifacts.apis.io/opsmill/overlays/opsmill-infrahub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opsmill-infrahub-overlay.yaml
- group: other
  href: https://artifacts.apis.io/opsmill/privacy/opsmill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opsmill-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opsmill/infrahub-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opsmill/infrahub-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opsmill/nornir-infrahub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opsmill/infrahub-solution-ai-dc
created: '2026-07-17'
description: OpsMill is the company behind Infrahub, an open-source, graph-based infrastructure data management platform that unifies a source of truth for network, data center, and cloud automation. Infrahub combines a flexible, extensible schema, native version control with branching and merging, and unified Git + graph-database storage, then exposes that data through a GraphQL API, a REST API, a Python SDK, the infrahubctl CLI, a web UI, and a Model Context Protocol (MCP) server so both automation pipelines and AI agents can query, propose, and review infrastructure changes with peer review and CI workflows built in.
finops:
- has_sources: true
  method: derived
  name: OpsMill Finops
  primary_unit: licence based on compute cores
  service_category: ''
  slug: opsmill-finops
  template: false
image: https://avatars.githubusercontent.com/u/118297816?v=4
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 12 tools listed.
  name: OpsMill MCP Server
  slug: infrahub-mcp
modified: '2026-10-06'
name: OpsMill
nav: Providers
network: true
overview: 'OpsMill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Artifact API, Auth API, Config API, and 13 more. Tagged areas include Company, Infrastructure Saas, Network Automation, Source of Truth, and Data Management.


  The OpsMill catalog on APIs.io includes 1 Spectral governance ruleset.


  OpsMill''s developer surface includes authentication, documentation, API reference, getting-started guide, sandbox, engineering blog, support, and 29 more developer resources.'
plans:
- name: OpsMill Plans Pricing
  plan_count: 2
  slug: opsmill-plans-pricing
- name: OpsMill Price Estimates
  plan_count: 0
  slug: opsmill-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: OpsMill API Rules
  rule_count: 43
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 7
  slug: opsmill-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.14
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 51.6
    developer_ergonomics: 79.1
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opsmill/opsmill-2026-08-07T190749.png
security:
- kind: authentication
  name: OpsMill Authentication
  slug: opsmill-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OpsMill Domain Security
  slug: opsmill-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opsmill
tags:
- Company
- Infrastructure Saas
- Network Automation
- Source of Truth
- Data Management
- GraphQL
- DevOps
- Configuration Management
- AIOps
- Open Source
website: https://opsmill.com/
---
