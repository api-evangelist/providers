---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: AI-powered query generation
  name: Omni AI API
  slug: omni-ai-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage organization-level AI credit usage
  name: Omni AI Credit Controls API
  slug: omni-ai-credit-controls-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'AI evaluation: manage prompt sets and runs used to score AI quality against curated prompt suites.'
  name: Omni AI Eval API
  slug: omni-ai-eval-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage AI-generated suggestions for shared models
  name: Omni AI Model Suggestions API
  slug: omni-ai-model-suggestions-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'Manage AI Routines: schedule recurring AI-powered tasks to run automatically on your data.'
  name: Omni AI Routines API
  slug: omni-ai-routines-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage API tokens (Organization keys, Personal Access Tokens, MCP OAuth grants)
  name: Omni API Tokens API
  slug: omni-api-tokens-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage connection environments database connections
  name: Omni Connection environments API
  slug: omni-connection-environments-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage database connections
  name: Omni Connections API
  slug: omni-connections-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Unified content retrieval (documents and folders)
  name: Omni Content API
  slug: omni-content-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Export and import dashboards
  name: Omni Content migration API
  slug: omni-content-migration-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Validate content against models and perform find/replace operations
  name: Omni Content validator API
  slug: omni-content-validator-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Download dashboards and tiles as PDF, PNG, XLSX, CSV, or JSON files
  name: Omni Dashboard downloads API
  slug: omni-dashboard-downloads-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: The Dashboard filters API from Omni — 1 operation(s) for dashboard filters.
  name: Omni Dashboard filters API
  slug: omni-dashboard-filters-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage dbt configuration for connections
  name: Omni Dbt API
  slug: omni-dbt-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Favorite and unfavorite documents
  name: Omni Document favorites API
  slug: omni-document-favorites-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Apply and manage labels on documents
  name: Omni Document labels API
  slug: omni-document-labels-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage document-level access
  name: Omni Document permissions API
  slug: omni-document-permissions-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create, retrieve, and manage documents
  name: Omni Documents API
  slug: omni-documents-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'A draft-based workflow for creating and editing documents: create a document, patch a draft, then publish. Replaces the one-shot `PUT`/`PATCH` v1 document write endpoints.'
  name: Omni Documents v2 API
  slug: omni-documents-v2-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage folder-level access
  name: Omni Folder permissions API
  slug: omni-folder-permissions-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create and organize content folders
  name: Omni Folders API
  slug: omni-folders-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Check status of asynchronous jobs
  name: Omni Jobs API
  slug: omni-jobs-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'Manage labels in an organization. Labels can be applied to documents and folders to help organize and categorize content. **Label types:** - **Basic labels**: Can be created and managed by any user - '
  name: Omni Labels API
  slug: omni-labels-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage model branches and merge changes
  name: Omni Model branches API
  slug: omni-model-branches-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage git configuration for shared models
  name: Omni Model git configuration API
  slug: omni-model-git-configuration-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create and manage data models
  name: Omni Models API
  slug: omni-models-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Execute workbook queries
  name: Omni Queries API
  slug: omni-queries-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage schedule recipients
  name: Omni Schedule recipients API
  slug: omni-schedule-recipients-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create and manage scheduled tasks
  name: Omni Schedules API
  slug: omni-schedules-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage automated schema refresh schedules for connections
  name: Omni Schema refresh schedules API
  slug: omni-schema-refresh-schedules-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Retrieve topic information from models
  name: Omni Topics API
  slug: omni-topics-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage CSV and spreadsheet uploads
  name: Omni Uploads API
  slug: omni-uploads-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage user attribute definitions
  name: Omni User attributes API
  slug: omni-user-attributes-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage model and connection role assignments for user groups
  name: Omni User group model roles API
  slug: omni-user-group-model-roles-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage user groups
  name: Omni User groups API
  slug: omni-user-groups-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage model and connection role assignments for users
  name: Omni User model roles API
  slug: omni-user-model-roles-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage users
  name: Omni Users API
  slug: omni-users-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Inspect your own user permissions
  name: Omni Whoami API
  slug: omni-whoami-api
artifact_total: 85
collections:
- collection_type: open
  name: Omni AI API
  slug: open-omni-ai-api
- collection_type: open
  name: Omni AI AI Credit Controls API
  slug: open-omni-ai-credit-controls-api
- collection_type: open
  name: Omni AI AI Eval API
  slug: open-omni-ai-eval-api
- collection_type: open
  name: Omni AI AI Model Suggestions API
  slug: open-omni-ai-model-suggestions-api
- collection_type: open
  name: Omni AI AI Routines API
  slug: open-omni-ai-routines-api
- collection_type: open
  name: Omni AI API Tokens API
  slug: open-omni-api-tokens-api
- collection_type: open
  name: Omni AI Connection environments API
  slug: open-omni-connection-environments-api
- collection_type: open
  name: Omni AI Connections API
  slug: open-omni-connections-api
- collection_type: open
  name: Omni AI Content API
  slug: open-omni-content-api
- collection_type: open
  name: Omni AI Content migration API
  slug: open-omni-content-migration-api
- collection_type: open
  name: Omni AI Content validator API
  slug: open-omni-content-validator-api
- collection_type: open
  name: Omni AI Dashboard downloads API
  slug: open-omni-dashboard-downloads-api
- collection_type: open
  name: Omni AI Dashboard filters API
  slug: open-omni-dashboard-filters-api
- collection_type: open
  name: Omni AI dbt API
  slug: open-omni-dbt-api
- collection_type: open
  name: Omni AI Document favorites API
  slug: open-omni-document-favorites-api
- collection_type: open
  name: Omni AI Document labels API
  slug: open-omni-document-labels-api
- collection_type: open
  name: Omni AI Document permissions API
  slug: open-omni-document-permissions-api
- collection_type: open
  name: Omni AI Documents API
  slug: open-omni-documents-api
- collection_type: open
  name: Omni AI Documents v2 API
  slug: open-omni-documents-v2-api
- collection_type: open
  name: Omni AI Folder permissions API
  slug: open-omni-folder-permissions-api
- collection_type: open
  name: Omni AI Folders API
  slug: open-omni-folders-api
- collection_type: open
  name: Omni AI Jobs API
  slug: open-omni-jobs-api
- collection_type: open
  name: Omni AI Labels API
  slug: open-omni-labels-api
- collection_type: open
  name: Omni AI Model branches API
  slug: open-omni-model-branches-api
- collection_type: open
  name: Omni AI Model git configuration API
  slug: open-omni-model-git-configuration-api
- collection_type: open
  name: Omni AI Models API
  slug: open-omni-models-api
- collection_type: open
  name: Omni AI Queries API
  slug: open-omni-queries-api
- collection_type: open
  name: Omni AI Schedule recipients API
  slug: open-omni-schedule-recipients-api
- collection_type: open
  name: Omni AI Schedules API
  slug: open-omni-schedules-api
- collection_type: open
  name: Omni AI Schema refresh schedules API
  slug: open-omni-schema-refresh-schedules-api
- collection_type: open
  name: Omni AI Topics API
  slug: open-omni-topics-api
- collection_type: open
  name: Omni AI Uploads API
  slug: open-omni-uploads-api
- collection_type: open
  name: Omni AI User attributes API
  slug: open-omni-user-attributes-api
- collection_type: open
  name: Omni AI User group model roles API
  slug: open-omni-user-group-model-roles-api
- collection_type: open
  name: Omni AI User groups API
  slug: open-omni-user-groups-api
- collection_type: open
  name: Omni AI User model roles API
  slug: open-omni-user-model-roles-api
- collection_type: open
  name: Omni AI Users API
  slug: open-omni-users-api
- collection_type: open
  name: Omni AI Who Am I API
  slug: open-omni-who-am-i-api
common:
- group: agent
  href: https://artifacts.apis.io/omni/mcp/omni-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/omni-hosted-mcp.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://omni.co/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/omni/capabilities/omni-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/omni-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://omni.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.omni.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omni.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.omni.co/api/api-explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omni.co/getting-started/developers
- group: company
  title: ''
  type: Blog
  url: https://omni.co/blog
- group: operate
  title: ''
  type: Support
  url: https://community.omni.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exploreomni
- group: start
  title: ''
  type: SignUp
  url: https://omni.co/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omni.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omni.co/privacy
- group: agent
  href: https://artifacts.apis.io/omni/llms/omni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omni-llms.txt
- group: build
  href: https://artifacts.apis.io/omni/packages/omni-packages.yml
  title: ''
  type: Packages
  url: packages/omni-packages.yml
- group: build
  href: https://artifacts.apis.io/omni/packages/omni-packages.yml
  title: ''
  type: SDKs
  url: packages/omni-packages.yml
- group: build
  href: https://artifacts.apis.io/omni/cli/omni-cli.yml
  title: ''
  type: CLI
  url: cli/omni-cli.yml
- group: agent
  href: https://artifacts.apis.io/omni/mcp/omni-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/omni-mcp.yml
- group: agent
  href: https://artifacts.apis.io/omni/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/omni/authentication/omni-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omni-authentication.yml
- group: design
  href: https://artifacts.apis.io/omni/conventions/omni-conventions.yml
  title: ''
  type: Conventions
  url: conventions/omni-conventions.yml
- group: design
  href: https://artifacts.apis.io/omni/errors/omni-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omni-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omni/lifecycle/omni-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/omni-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omniapp.co
- group: operate
  href: https://artifacts.apis.io/omni/changelog/omni-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/omni-changelog.yml
- group: design
  href: https://artifacts.apis.io/omni/conformance/omni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omni-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://omni.co/security
- group: design
  href: https://artifacts.apis.io/omni/data-model/omni-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omni-data-model.yml
- group: other
  href: https://artifacts.apis.io/omni/overlays/omni-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/omni-openapi-overlay.yaml
- group: start
  href: https://artifacts.apis.io/omni/sandbox/omni-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/omni-sandbox.yml
- group: design
  href: https://artifacts.apis.io/omni/components/omni-components.yml
  title: ''
  type: Components
  url: components/omni-components.yml
- group: auth
  href: https://artifacts.apis.io/omni/security/omni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omni-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/omni/security/omni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/omni-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/omni/security/omni-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/omni-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://omni.co/security
- group: commercial
  href: https://artifacts.apis.io/omni/terms/omni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omni/privacy/omni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omni/compliance/omni-compliance.yml
  title: ''
  type: Attestations
  url: compliance/omni-compliance.yml
- group: other
  href: https://artifacts.apis.io/omni/eligibility/omni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omni-eligibility.yml
created: '2026-07-17'
description: Omni is an AI-powered business intelligence and embedded analytics platform that turns a governed semantic model into a trusted source of truth for people and AI agents. It connects to warehouses like Snowflake, BigQuery, Databricks and Postgres, layers a git-versioned modeling layer (with dbt integration) on top, and exposes everything through a 187-operation REST API, a first-party CLI, an embed SDK, and a hosted MCP server for natural-language querying from Claude, ChatGPT, Cursor and more. Omni is backed by GV, ICONIQ Capital and Redpoint Ventures.
image: https://omni.co/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at <YOUR-OMNI-INSTANCE> over HTTP; 6 tools listed.
  name: Omni MCP Server
  slug: omni
modified: '2026-10-06'
name: Omni
nav: Providers
network: true
overview: 'Omni publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including AI API, AI Credit Controls API, AI Eval API, and 35 more. Tagged areas include Company, Artificial Intelligence, Analytics, Business Intelligence, and Data.


  The Omni catalog on APIs.io includes 1 Spectral governance ruleset.


  Omni''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, CLI, and 33 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Omni API Rules
  rule_count: 73
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 17
  slug: omni-rules
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.55
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 67.2
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 64.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/omni/omni-2026-08-07T190144.png
security:
- kind: authentication
  name: Omni Authentication
  slug: omni-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Omni Domain Security
  slug: omni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Omni Vulnerability Disclosure
  slug: omni-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Omni Trust Center
  slug: omni-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: Generate and run a query with Omni AI
  slug: omni-ai-generate-query
- name: Create and manage Omni documents
  slug: omni-manage-documents
- name: Run a query against an Omni model
  slug: omni-run-a-query
slug: omni
tags:
- Company
- Artificial Intelligence
- Analytics
- Business Intelligence
- Data
- Embedded Analytics
- Semantic Layer
- MCP
website: https://omni.co
---
