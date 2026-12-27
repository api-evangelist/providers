---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: SaturnSQL Agentic Access
  operation_count: 37
  slug: saturnsql-com-agentic-access
  summary_line: 37 operations · 22 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: Create and manage scoped sat_live_ keys for scripts and agents
  name: SaturnSQL API Keys API
  slug: saturnsql-com-api-keys-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: Log in and refresh session tokens
  name: SaturnSQL Authentication API
  slug: saturnsql-com-authentication-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: Discover the databases you can query
  name: SaturnSQL Connections API
  slug: saturnsql-com-connections-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: The Context API from SaturnSQL — 7 operation(s) for context.
  name: SaturnSQL Context API
  slug: saturnsql-com-context-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: The Governance API from SaturnSQL — 2 operation(s) for governance.
  name: SaturnSQL Governance API
  slug: saturnsql-com-governance-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: Save, list, execute and review SQL
  name: SaturnSQL Queries API
  slug: saturnsql-com-queries-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: Present a saved query as a form its audience fills in, without ever showing them the SQL
  name: SaturnSQL Reports API
  slug: saturnsql-com-reports-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: Schedule saved queries to export to Google Sheets or Slack
  name: SaturnSQL Schedules API
  slug: saturnsql-com-schedules-api
- baseURL: https://saturnsql.com/api
  baseurl_source: declared
  description: Inspect tables and columns before writing SQL
  name: SaturnSQL Schema API
  slug: saturnsql-com-schema-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/saturnsql-com/capabilities/saturnsql-com-capability-edges.yml
  title: SaturnSQL Business Capability Map
  type: CapabilityMap
  url: capabilities/saturnsql-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saturnsql-com/agentic-access/saturnsql-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saturnsql-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/saturnsql-com/plans/saturnsql-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saturnsql-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saturnsql-com/rules/saturnsql-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saturnsql-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saturnsql-com/json-ld/saturnsql-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saturnsql-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/saturnsql-com/vocabulary/saturnsql-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saturnsql-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saturnsql-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saturnsql-com/data-model/saturnsql-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saturnsql-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/saturnsql-com/changelog/saturnsql-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/saturnsql-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/saturnsql-com/authentication/saturnsql-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saturnsql-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/saturnsql-com/errors/saturnsql-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saturnsql-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saturnsql-com/conformance/saturnsql-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saturnsql-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saturnsql-com/llms/saturnsql-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saturnsql-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/saturnsql-com/well-known/saturnsql-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturnsql-com-security.txt
- group: agent
  href: https://artifacts.apis.io/saturnsql-com/well-known/saturnsql-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saturnsql-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/saturnsql-com/hosts/saturnsql-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saturnsql-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saturnsql-com/vendors/saturnsql-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saturnsql-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saturnsql.com/compliance/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://saturnsql.com/help
- group: auth
  title: ''
  type: Security
  url: https://saturnsql.com/help/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saturnsql.com/compliance/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://saturnsql.com/pricing
- group: start
  title: ''
  type: Login
  url: https://saturnsql.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://saturnsql.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://saturnsql.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://saturnsql.com/help/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://saturnsql.com/docs/api
- group: auth
  href: https://artifacts.apis.io/saturnsql-com/security/saturnsql-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saturnsql-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saturnsql-com/security/saturnsql-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saturnsql-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saturnsql.com/
created: '2026-11-23'
description: SaturnSQL provides a collaborative, cloud‑based platform that lets teams share database access, run queries, and schedule results to destinations like Google Sheets or Slack. It supports major databases such as PostgreSQL, MySQL, SQL Server, Oracle, Redshift, ClickHouse, BigQuery and DynamoDB. Users can leverage AI assistants like Claude or ChatGPT to generate queries, and the service offers both a web UI and desktop apps for macOS and Linux. Pricing includes a free tier and paid plans starting at €19/month, targeting analysts, engineers, and data teams seeking self‑service analytics, reverse‑ETL, and AI‑assisted SQL editing.
image: https://saturnsql.com/opengraph-image
json_schemas:
- name: ChartSpec
  property_count: 4
  slug: saturnsql-com-chart-spec
- name: QueryResult
  property_count: 2
  slug: saturnsql-com-query-result
- name: QueryVariable
  property_count: 5
  slug: saturnsql-com-query-variable
- name: ReportMeta
  property_count: 6
  slug: saturnsql-com-report-meta
- name: SavedQuery
  property_count: 12
  slug: saturnsql-com-saved-query
- name: Schedule
  property_count: 16
  slug: saturnsql-com-schedule
jsonld:
- class_count: 13
  name: Saturnsql Com Context
  property_count: 66
  slug: saturnsql-com-context
layout: provider
modified: '2026-11-23'
name: SaturnSQL
nav: Providers
network: true
overview: 'SaturnSQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including API Keys API, Authentication API, Connections API, and 6 more. Tagged areas include Database, Collaboration, AI Assistant, Analytics, and Software-as-a-Service.


  The SaturnSQL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SaturnSQL''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: SaturnSQL Plans Pricing
  plan_count: 4
  slug: saturnsql-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SaturnSQL API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: saturnsql-com-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.81
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 73.8
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: SaturnSQL Authentication
  slug: saturnsql-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SaturnSQL Domain Security
  slug: saturnsql-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SaturnSQL Vulnerability Disclosure
  slug: saturnsql-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: saturnsql-com-create-and-list-api-keys
  slug: saturnsql-com-create-and-list-api-keys
  url: https://artifacts.apis.io/saturnsql-com/skills/saturnsql-com-create-and-list-api-keys.md
- name: saturnsql-com-create-and-run-schedule
  slug: saturnsql-com-create-and-run-schedule
  url: https://artifacts.apis.io/saturnsql-com/skills/saturnsql-com-create-and-run-schedule.md
- name: saturnsql-com-governance-change-workflow
  slug: saturnsql-com-governance-change-workflow
  url: https://artifacts.apis.io/saturnsql-com/skills/saturnsql-com-governance-change-workflow.md
- name: saturnsql-com-manage-context-definitions
  slug: saturnsql-com-manage-context-definitions
  url: https://artifacts.apis.io/saturnsql-com/skills/saturnsql-com-manage-context-definitions.md
slug: saturnsql-com
tags:
- Database
- Collaboration
- AI Assistant
- Analytics
- Software-as-a-Service
website: https://saturnsql.com/
---
