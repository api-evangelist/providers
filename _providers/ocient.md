---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://docs.ocient.com/api-playgrounds/ocient-http-query-api
  baseurl_source: declared
  description: The Ocient HTTP Query API API from Ocient — 10 operation(s) for ocient http query api.
  name: Ocient HTTP Query API
  phrasing_intents:
  - id: postOcientHttpQueryApiExecute
    intent: Run a SQL statement and stream results
    question: How do I run a complex SQL query and get results back as they arrive?
  - id: getOcientHttpQueryApiExecute
    intent: Run a simple SQL query via GET
    question: Can I run a short SQL statement by passing it in the URL?
  - id: getOcientHttpQueryApiInfo
    intent: Get system version and API info
    question: What version of the Ocient System and HTTP Query API server am I connected to?
  - id: postOcientHttpQueryApiLogin
    intent: Log in and get an access token
    question: How do I authenticate a username and password to get an access token?
  - id: postOcientHttpQueryApiLogout
    intent: End the current session
    question: How do I end my current SQL session without invalidating my access token?
  - id: postOcientHttpQueryApiSsoAuthentication
    intent: Start single sign-on authentication
    question: How do I start SSO authentication and get redirected to the identity provider?
  - id: getOcientHttpQueryApiCallback
    intent: Exchange the SSO code for a token
    question: After logging in with SSO, how do I exchange the authorization code for a token?
  - id: postOcientHttpQueryApiSsoToken
    intent: Exchange an SSO token for an Ocient token
    question: How do I trade an OpenID identity or access token for an Ocient access token?
  phrasing_ops: 11
  slug: ocient-ocient-http-query-api-api
- baseURL: https://docs.ocient.com/api-playgrounds/ocient-http-query-api
  baseurl_source: declared
  description: The System Information REST Endpoints API from Ocient — 6 operation(s) for system information rest endpoints.
  name: Ocient System Information REST Endpoints API
  phrasing_intents:
  - id: getSystemInformationRestEndpointsGetStatistics
    intent: Get node statistics
    question: What are the statistics for each node in the database?
  - id: getSystemInformationRestEndpointsGetVersion
    intent: Get the software version
    question: Which version of the software is running?
  - id: getSystemInformationRestEndpointsGetStatus
    intent: Get the software status
    question: Is the software running and healthy?
  - id: getSystemInformationRestEndpointsGetConfiguration
    intent: Get this node's configuration
    question: What configuration does this node use?
  - id: getSystemInformationRestEndpointsGetConfigurationOfWholeSystem
    intent: Get the system-wide configuration
    question: What is the configuration of the whole system?
  - id: getSystemInformationRestEndpointsGetConfigurationParameters
    intent: Get configuration parameter values
    question: What are the current values of the configuration parameters?
  phrasing_ops: 6
  slug: ocient-system-information-rest-endpoints-api
artifact_total: 15
collections:
- collection_type: open
  name: Generated API methods Ocient HTTP Query API API
  slug: open-ocient-ocient-http-query-api-api
- collection_type: open
  name: Generated API methods System Information REST Endpoints API
  slug: open-ocient-system-information-rest-endpoints-api
common:
- group: commercial
  href: https://artifacts.apis.io/ocient/plans/ocient-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ocient-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ocient/security/ocient-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ocient-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ocient/security/ocient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ocient.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ocient.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ocient.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ocient.com/ocient-http-query-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ocient.com/connect-to-ocient
- group: company
  title: ''
  type: Blog
  url: https://ocient.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://ocient.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ocient
- group: operate
  title: ''
  type: Support
  url: https://ocient.com/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://ocient.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ocient.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocient.com/privacy-statement/
- group: auth
  title: ''
  type: Compliance
  url: https://ocient.com/security-and-compliance/
- group: docs
  title: ''
  type: SecurityGuide
  url: https://docs.ocient.com/ocient-security-guide
- group: docs
  href: https://artifacts.apis.io/ocient/openapi/_original/ocient-http-query-api-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/ocient-http-query-api-openapi-original.json
- group: build
  href: https://artifacts.apis.io/ocient/packages/ocient-packages.yml
  title: ''
  type: Packages
  url: packages/ocient-packages.yml
- group: build
  href: https://artifacts.apis.io/ocient/packages/ocient-packages.yml
  title: ''
  type: SDKs
  url: packages/ocient-packages.yml
- group: build
  href: https://artifacts.apis.io/ocient/cli/ocient-cli.yml
  title: ''
  type: CLI
  url: cli/ocient-cli.yml
- group: auth
  href: https://artifacts.apis.io/ocient/authentication/ocient-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocient-authentication.yml
- group: design
  href: https://artifacts.apis.io/ocient/conventions/ocient-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ocient-conventions.yml
- group: design
  href: https://artifacts.apis.io/ocient/errors/ocient-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ocient-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ocient/errors/ocient-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/ocient-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ocient/lifecycle/ocient-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ocient-lifecycle.yml
- group: design
  title: ''
  type: VersionCompatibility
  url: https://docs.ocient.com/version-compatibility
- group: operate
  href: https://artifacts.apis.io/ocient/changelog/ocient-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ocient-changelog.yml
- group: design
  href: https://artifacts.apis.io/ocient/conformance/ocient-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ocient-conformance.yml
- group: design
  href: https://artifacts.apis.io/ocient/data-model/ocient-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ocient-data-model.yml
- group: other
  href: https://artifacts.apis.io/ocient/overlays/ocient-http-query-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocient-http-query-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ocient/well-known/ocient-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ocient-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ocient/llms/ocient-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocient-llms.txt
- group: agent
  href: https://artifacts.apis.io/ocient/mcp/ocient-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ocient-mcp.yml
- group: build
  href: https://artifacts.apis.io/ocient/mcp/ocient-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ocient-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ocient/a2a/ocient-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ocient-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ocient/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:info@ocient.com
- group: commercial
  href: https://artifacts.apis.io/ocient/terms/ocient-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ocient-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ocient/privacy/ocient-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ocient-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ocient/compliance/ocient-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ocient-compliance.yml
- group: other
  href: https://artifacts.apis.io/ocient/eligibility/ocient-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ocient-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ocient/ai-preferences/ocient-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ocient-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ocient/data-license/ocient-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ocient-data-license.yml
created: '2026-08-02'
description: Ocient is a Chicago-based data platform company founded in 2016 that builds OcientAIQ, a unified data platform for petabyte-scale analytics and production AI. Its Compute-Adjacent Storage Architecture (CASA) colocates NVMe storage with compute so that ingest, query optimization, machine learning, geospatial analysis, security and governance run against very large datasets without moving the data. The platform is reached with standard SQL over a JDBC driver, the pyocient Python DB-API 2.0 driver, a SQLAlchemy dialect, an Apache Spark connector, and an HTTP Query API that executes SQL statements over REST and returns JSON. Ocient serves communications service providers, national security and intelligence, adtech, and financial services customers, and offers OcientCloud, customer-deployed, and hybrid deployment models.
finops:
- has_sources: true
  method: derived
  name: Ocient Finops
  primary_unit: ''
  service_category: ''
  slug: ocient-finops
  template: true
image: https://ocient.com/wp-content/uploads/2024/03/logo_adjust-2r.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.ocient.com over HTTP; 3 tools listed.
  name: Ocient Documentation
  slug: ocient-documentation
modified: '2026-09-16'
name: Ocient
nav: Providers
network: true
overview: 'Ocient publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: HTTP Query API and System Information REST Endpoints API. Tagged areas include Company, Data, Analytics, Data Warehouse, and Database.


  The Ocient catalog on APIs.io includes 1 Spectral governance ruleset.


  Ocient''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, CLI, and 37 more developer resources.'
plans:
- name: Ocient Plans Pricing
  plan_count: 3
  slug: ocient-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Ocient API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: ocient-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.26
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 52.6
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ocient/ocient-2026-08-07T185927.png
security:
- kind: authentication
  name: Ocient Authentication
  slug: ocient-authentication
  summary_line: http/openIdConnect · 0 schemes
- kind: domain-security
  name: Ocient Domain Security
  slug: ocient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ocient Trust Center
  slug: ocient-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 4
skills:
- name: Execute SQL over the Ocient HTTP Query API
  slug: ocient-execute-sql-over-http
  url: https://artifacts.apis.io/ocient/skills/ocient-execute-sql-over-http.md
- name: Inspect Ocient System health and configuration
  slug: ocient-inspect-system-health
  url: https://artifacts.apis.io/ocient/skills/ocient-inspect-system-health.md
- name: Ocient
  slug: ocient-ocient-skill
  url: https://artifacts.apis.io/ocient/skills/ocient-ocient-skill.md
- name: Authenticate to Ocient with OpenID Connect SSO
  slug: ocient-sso-device-grant
  url: https://artifacts.apis.io/ocient/skills/ocient-sso-device-grant.md
slug: ocient
tags:
- Company
- Data
- Analytics
- Data Warehouse
- Database
- SQL
- Artificial Intelligence
- Machine Learning
- Big Data
- Geospatial
- A2A
website: https://ocient.com/
---
