---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Dremio | Intelligent Lakehouse Platform Agentic Access
  operation_count: 20
  slug: dremio-intelligent-lakehouse-platform-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- description: Dremio is an agentic lakehouse platform built natively on Apache Iceberg, Polaris, and Arrow. It provides AI-powered analytics, an intelligent SQL query engine, an AI semantic layer, and an open catal
  name: Dremio | Intelligent Lakehouse Platform
  slug: dremio-intelligent-lakehouse-platform
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The Authentication API from Dremio | Intelligent Lakehouse Platform — 1 operation(s) for authentication.
  name: Dremio | Intelligent Lakehouse Platform Authentication API
  phrasing_intents:
  - id: login
    intent: Sign in and get an auth token
    question: How do I get an auth token for Dremio using my username and password?
  phrasing_ops: 1
  slug: dremio-intelligent-lakehouse-platform-authentication-api
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The Catalog API from Dremio | Intelligent Lakehouse Platform — 3 operation(s) for catalog.
  name: Dremio | Intelligent Lakehouse Platform Catalog API
  phrasing_intents:
  - id: listCatalog
    intent: Browse the top-level catalog
    question: What spaces, sources and home folders are at the top level of my catalog?
  - id: getCatalogEntity
    intent: Look up a catalog item by its ID
    question: How do I fetch the details of a dataset or folder when I only have its ID?
  - id: deleteCatalogEntity
    intent: Delete a catalog item
    question: How do I remove a dataset, folder or space from the catalog?
  - id: getCatalogByPath
    intent: Look up a catalog item by its path
    question: How do I find a dataset by its dotted path instead of its ID?
  phrasing_ops: 4
  slug: dremio-intelligent-lakehouse-platform-catalog-api
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The Jobs API from Dremio | Intelligent Lakehouse Platform — 4 operation(s) for jobs.
  name: Dremio | Intelligent Lakehouse Platform Jobs API
  phrasing_intents:
  - id: submitJob
    intent: Run a SQL query as a job
    question: How do I run a SQL query against my lakehouse through the API?
  - id: getJob
    intent: Check a query job's status
    question: Has my SQL query job finished running yet?
  - id: getJobResults
    intent: Fetch the results of a finished job
    question: Where do I get the rows my completed query returned?
  - id: cancelJob
    intent: Cancel a running query job
    question: How do I stop a SQL query that's taking too long?
  phrasing_ops: 4
  slug: dremio-intelligent-lakehouse-platform-jobs-api
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The PAT API from Dremio | Intelligent Lakehouse Platform — 1 operation(s) for pat.
  name: Dremio | Intelligent Lakehouse Platform PAT API
  phrasing_intents:
  - id: listUserTokens
    intent: List a user's personal access tokens
    question: Which personal access tokens does a given user have?
  - id: createUserToken
    intent: Create a personal access token for a user
    question: How do I generate a new personal access token for a user?
  phrasing_ops: 2
  slug: dremio-intelligent-lakehouse-platform-pat-api
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The Reflections API from Dremio | Intelligent Lakehouse Platform — 2 operation(s) for reflections.
  name: Dremio | Intelligent Lakehouse Platform Reflections API
  phrasing_intents:
  - id: listReflections
    intent: List reflections
    question: What reflections exist across my datasets?
  - id: createReflection
    intent: Create a reflection to accelerate queries
    question: How do I add a new reflection to speed up queries on a dataset?
  - id: getReflection
    intent: Get a reflection's details
    question: How do I see how a specific reflection is configured?
  - id: updateReflection
    intent: Update an existing reflection
    question: How do I change a reflection I already created?
  - id: deleteReflection
    intent: Delete a reflection
    question: How do I drop a reflection I no longer need?
  phrasing_ops: 5
  slug: dremio-intelligent-lakehouse-platform-reflections-api
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The Roles API from Dremio | Intelligent Lakehouse Platform — 1 operation(s) for roles.
  name: Dremio | Intelligent Lakehouse Platform Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles
    question: What roles are defined in my Dremio instance?
  phrasing_ops: 1
  slug: dremio-intelligent-lakehouse-platform-roles-api
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The Scripts API from Dremio | Intelligent Lakehouse Platform — 1 operation(s) for scripts.
  name: Dremio | Intelligent Lakehouse Platform Scripts API
  phrasing_intents:
  - id: listScripts
    intent: List saved SQL scripts
    question: Which SQL scripts have been saved?
  - id: createScript
    intent: Save a new SQL script
    question: How do I save a SQL query as a reusable script?
  phrasing_ops: 2
  slug: dremio-intelligent-lakehouse-platform-scripts-api
- baseURL: https://{hostname}/api/v3
  baseurl_source: declared
  description: The Sources API from Dremio | Intelligent Lakehouse Platform — 1 operation(s) for sources.
  name: Dremio | Intelligent Lakehouse Platform Sources API
  phrasing_intents:
  - id: listSources
    intent: List connected data sources
    question: Which data sources are connected to my lakehouse?
  phrasing_ops: 1
  slug: dremio-intelligent-lakehouse-platform-sources-api
artifact_total: 33
collections:
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication API
  slug: open-dremio-intelligent-lakehouse-platform-authentication-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication Catalog API
  slug: open-dremio-intelligent-lakehouse-platform-catalog-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication Jobs API
  slug: open-dremio-intelligent-lakehouse-platform-jobs-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication PAT API
  slug: open-dremio-intelligent-lakehouse-platform-pat-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication Reflections API
  slug: open-dremio-intelligent-lakehouse-platform-reflections-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication Roles API
  slug: open-dremio-intelligent-lakehouse-platform-roles-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication Scripts API
  slug: open-dremio-intelligent-lakehouse-platform-scripts-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST Authentication Sources API
  slug: open-dremio-intelligent-lakehouse-platform-sources-api
- collection_type: open
  name: Dremio Intelligent Lakehouse REST API
  slug: open-dremio-intelligent-lakehouse-platform
common:
- group: commercial
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/finops/dremio-intelligent-lakehouse-platform-finops.yml
  title: ''
  type: FinOps
  url: finops/dremio-intelligent-lakehouse-platform-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dremio
- group: agent
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/mcp/dremio-intelligent-lakehouse-platform-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dremio-intelligent-lakehouse-platform-mcp.yml
- group: build
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/mcp/dremio-intelligent-lakehouse-platform-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dremio-intelligent-lakehouse-platform-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/well-known/dremio-intelligent-lakehouse-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dremio-intelligent-lakehouse-platform-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/well-known/dremio-intelligent-lakehouse-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dremio-intelligent-lakehouse-platform-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.dremio.com/platform/security/responsible-disclosure-limitations/
- group: auth
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/security/dremio-intelligent-lakehouse-platform-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dremio-intelligent-lakehouse-platform-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dremio.com/
- group: build
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/packages/dremio-intelligent-lakehouse-platform-packages.yml
  title: ''
  type: Packages
  url: packages/dremio-intelligent-lakehouse-platform-packages.yml
- group: build
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/packages/dremio-intelligent-lakehouse-platform-packages.yml
  title: ''
  type: SDKs
  url: packages/dremio-intelligent-lakehouse-platform-packages.yml
- group: build
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/cli/dremio-intelligent-lakehouse-platform-cli.yml
  title: ''
  type: CLI
  url: cli/dremio-intelligent-lakehouse-platform-cli.yml
- group: design
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/conventions/dremio-intelligent-lakehouse-platform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dremio-intelligent-lakehouse-platform-conventions.yml
- group: design
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/conventions/dremio-intelligent-lakehouse-platform-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dremio-intelligent-lakehouse-platform-conventions.yml
- group: design
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/conformance/dremio-intelligent-lakehouse-platform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dremio-intelligent-lakehouse-platform-conformance.yml
- group: design
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/errors/dremio-intelligent-lakehouse-platform-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dremio-intelligent-lakehouse-platform-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/lifecycle/dremio-intelligent-lakehouse-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dremio-intelligent-lakehouse-platform-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dremio.com/
- group: operate
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/changelog/dremio-intelligent-lakehouse-platform-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dremio-intelligent-lakehouse-platform-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/scopes/dremio-intelligent-lakehouse-platform-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dremio-intelligent-lakehouse-platform-scopes.yml
- group: design
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/data-model/dremio-intelligent-lakehouse-platform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dremio-intelligent-lakehouse-platform-data-model.yml
- group: start
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/sandbox/dremio-intelligent-lakehouse-platform-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dremio-intelligent-lakehouse-platform-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/rate-limits/dremio-intelligent-lakehouse-platform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dremio-intelligent-lakehouse-platform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/plans/dremio-intelligent-lakehouse-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dremio-intelligent-lakehouse-platform-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/llms/dremio-intelligent-lakehouse-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dremio-intelligent-lakehouse-platform-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dremio.com/dremio-cloud/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dremio.com/dremio-cloud/get-started/quick-tour
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dremio.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.dremio.cloud/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dremio.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dremio.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.dremio.com/hc/en-us
- group: agent
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/agentic-access/dremio-intelligent-lakehouse-platform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dremio-intelligent-lakehouse-platform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/security/dremio-intelligent-lakehouse-platform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dremio-intelligent-lakehouse-platform-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/security/dremio-intelligent-lakehouse-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dremio-intelligent-lakehouse-platform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/authentication/dremio-intelligent-lakehouse-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dremio-intelligent-lakehouse-platform-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dremio
- group: company
  title: ''
  type: Website
  url: https://www.dremio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dremio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dremio.com/
- group: operate
  title: ''
  type: Community
  url: https://community.dremio.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.dremio.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.dremio.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.dremio.com/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/terms/dremio-intelligent-lakehouse-platform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dremio-intelligent-lakehouse-platform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/privacy/dremio-intelligent-lakehouse-platform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dremio-intelligent-lakehouse-platform-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/compliance/dremio-intelligent-lakehouse-platform-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dremio-intelligent-lakehouse-platform-compliance.yml
- group: other
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/eligibility/dremio-intelligent-lakehouse-platform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dremio-intelligent-lakehouse-platform-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/ai-preferences/dremio-intelligent-lakehouse-platform-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dremio-intelligent-lakehouse-platform-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/data-license/dremio-intelligent-lakehouse-platform-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dremio-intelligent-lakehouse-platform-data-license.yml
created: '2025-07-15'
description: Dremio is an agentic lakehouse platform built natively on Apache Iceberg, Polaris, and Arrow, combining AI-powered analytics with unified data access and governance across multiple data sources without requiring ETL pipelines.
finops:
- has_sources: true
  method: derived
  name: Dremio | Intelligent Lakehouse Platform Finops
  primary_unit: dcu (dremio compute unit)
  service_category: ''
  slug: dremio-intelligent-lakehouse-platform-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dremio-intelligent-lakehouse-platform.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dremio.cloud over HTTP requiring OAuth; 3 tools listed.
  name: Dremio | Intelligent Lakehouse Platform MCP Server
  slug: dremio
modified: '2026-09-06'
name: Dremio | Intelligent Lakehouse Platform
nav: Providers
network: true
overview: 'Dremio | Intelligent Lakehouse Platform publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Catalog API, Jobs API, and 6 more. Tagged areas include Data, Analytics, Lakehouse, Apache Iceberg, and SQL.


  The Dremio | Intelligent Lakehouse Platform catalog on APIs.io includes 1 Spectral governance ruleset.


  Dremio | Intelligent Lakehouse Platform''s developer surface includes CLI, changelog, sandbox, API reference, getting-started guide, pricing, signup flow, and 44 more developer resources.'
plans:
- name: Dremio | Intelligent Lakehouse Platform Plans Pricing
  plan_count: 2
  slug: dremio-intelligent-lakehouse-platform-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 9
  name: Dremio | Intelligent Lakehouse Platform Rate Limits
  slug: dremio-intelligent-lakehouse-platform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Dremio | Intelligent Lakehouse Platform API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: dremio-intelligent-lakehouse-platform-rules
scopes:
- name: Dremio | Intelligent Lakehouse Platform Scopes
  scope_count: 2
  slug: dremio-intelligent-lakehouse-platform-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode/tokenExchange
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.37
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 50.8
    developer_ergonomics: 80.8
    discoverability: 68.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 70.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dremio-intelligent-lakehouse-platform/dremio-intelligent-lakehouse-platform-2026-06-20T180225.png
security:
- kind: authentication
  name: Dremio | Intelligent Lakehouse Platform Authentication
  slug: dremio-intelligent-lakehouse-platform-authentication
  summary_line: http/oauth2 · 6 schemes
- kind: domain-security
  name: Dremio | Intelligent Lakehouse Platform Domain Security
  slug: dremio-intelligent-lakehouse-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dremio | Intelligent Lakehouse Platform Vulnerability Disclosure
  slug: dremio-intelligent-lakehouse-platform-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dremio | Intelligent Lakehouse Platform Trust Center
  slug: dremio-intelligent-lakehouse-platform-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, HIPAA
skill_count: 4
skills:
- name: Authenticate an agent to Dremio
  slug: dremio-intelligent-lakehouse-platform-authenticate
  url: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/skills/dremio-intelligent-lakehouse-platform-authenticate.md
- name: Explore the Dremio catalog and describe a dataset
  slug: dremio-intelligent-lakehouse-platform-explore-catalog
  url: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/skills/dremio-intelligent-lakehouse-platform-explore-catalog.md
- name: Manage Dremio Reflections safely
  slug: dremio-intelligent-lakehouse-platform-manage-reflections
  url: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/skills/dremio-intelligent-lakehouse-platform-manage-reflections.md
- name: Run a SQL query on Dremio and read the results
  slug: dremio-intelligent-lakehouse-platform-run-sql-query
  url: https://artifacts.apis.io/dremio-intelligent-lakehouse-platform/skills/dremio-intelligent-lakehouse-platform-run-sql-query.md
slug: dremio-intelligent-lakehouse-platform
tags:
- Data
- Analytics
- Lakehouse
- Apache Iceberg
- SQL
- Artificial Intelligence
website: https://www.dremio.com/
---
