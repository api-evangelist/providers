---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.dune.com
  baseurl_source: declared
  description: 'Dune Analytics API as documented publicly: 34 operations. Contract generated from the documentation by API Evangelist (2026-10-26); not the provider''s own document.'
  name: Dune Analytics API
  slug: duneanalytics-com-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/duneanalytics-com/capabilities/duneanalytics-com-capability-edges.yml
  title: Dune Analytics Business Capability Map
  type: CapabilityMap
  url: capabilities/duneanalytics-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dune.com/web-app/okta-sso
- group: operate
  href: https://artifacts.apis.io/duneanalytics-com/rate-limits/duneanalytics-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/duneanalytics-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/duneanalytics-com/plans/duneanalytics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duneanalytics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/duneanalytics-com/rules/duneanalytics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/duneanalytics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/duneanalytics-com/json-ld/duneanalytics-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duneanalytics-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/duneanalytics-com/vocabulary/duneanalytics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duneanalytics-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/duneanalytics-com/data-model/duneanalytics-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duneanalytics-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/duneanalytics-com/cli/duneanalytics-com-cli.yml
  title: ''
  type: CLI
  url: cli/duneanalytics-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/duneanalytics-com/changelog/duneanalytics-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/duneanalytics-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/duneanalytics-com/conventions/duneanalytics-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duneanalytics-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/duneanalytics-com/authentication/duneanalytics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duneanalytics-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/duneanalytics-com/lifecycle/duneanalytics-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/duneanalytics-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dune.com/
- group: design
  href: https://artifacts.apis.io/duneanalytics-com/lifecycle/duneanalytics-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duneanalytics-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duneanalytics-com/conformance/duneanalytics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duneanalytics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/duneanalytics-com/llms/duneanalytics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duneanalytics-com-llms.txt
- group: other
  href: https://artifacts.apis.io/duneanalytics-com/a2a/duneanalytics-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/duneanalytics-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/duneanalytics-com/mcp/duneanalytics-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duneanalytics-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/duneanalytics-com/well-known/duneanalytics-com-demo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duneanalytics-com-demo-security.txt
- group: agent
  href: https://artifacts.apis.io/duneanalytics-com/well-known/duneanalytics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duneanalytics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/duneanalytics-com/hosts/duneanalytics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duneanalytics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/duneanalytics-com/vendors/duneanalytics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duneanalytics-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dune.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dune.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dune.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://dune.com/press
- group: start
  title: ''
  type: Login
  url: https://dune.com/auth/login
- group: auth
  href: https://artifacts.apis.io/duneanalytics-com/security/duneanalytics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duneanalytics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duneanalytics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dune.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dune.com/api-reference/overview/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://dune.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://dune.com/blog
- group: operate
  title: ''
  type: Support
  url: https://dune.com/contact
- group: commercial
  href: https://artifacts.apis.io/duneanalytics-com/terms/duneanalytics-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/duneanalytics-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/duneanalytics-com/privacy/duneanalytics-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duneanalytics-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/duneanalytics-com/compliance/duneanalytics-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/duneanalytics-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/duneanalytics-com/eligibility/duneanalytics-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/duneanalytics-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/duneanalytics-com/ai-preferences/duneanalytics-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/duneanalytics-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/duneanalytics-com/data-license/duneanalytics-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/duneanalytics-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.dune.com/openapi.json
  - status: 401
    url: https://api.dune.com/mcp/v1
  - status: 200
    url: https://duneanalytics.com
  reason: partner-login
  state: gated
created: '2026-10-25'
description: Dune Analytics provides on‑chain data and analytics for crypto markets, offering a platform where users can explore, query, and visualize blockchain datasets across multiple chains. It serves institutional investors, developers, and analysts with market data feeds, custom dashboards, and API access to raw blockchain events, enabling data‑driven decisions in decentralized finance, stablecoins, real‑world assets, and more.
finops:
- has_sources: true
  method: derived
  name: Dune Analytics Finops
  primary_unit: ''
  service_category: ''
  slug: duneanalytics-com-finops
  template: true
image: https://dune.com/assets/Dune-Opengraph.png
json_schemas:
- name: PatchV1QueryQueryidResponse
  property_count: 7
  slug: duneanalytics-com-patch-v1-query-queryid-response
- name: PostApiV1ContractsDecodeRequest
  property_count: 1
  slug: duneanalytics-com-post-api-v1-contracts-decode-request
- name: PostApiV1UsageResponse
  property_count: 5
  slug: duneanalytics-com-post-api-v1-usage-response
- name: PostV1DatasetsSearchRequest
  property_count: 11
  slug: duneanalytics-com-post-v1-datasets-search-request
- name: PostV1QueryQueryidPrivateResponse
  property_count: 7
  slug: duneanalytics-com-post-v1-query-queryid-private-response
- name: PostV1QueryRequest
  property_count: 7
  slug: duneanalytics-com-post-v1-query-request
jsonld:
- class_count: 28
  name: Duneanalytics Com Context
  property_count: 38
  slug: duneanalytics-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.dune.com.
  name: Dune Analytics MCP Server
  slug: duneanalytics-com-mcp-yml
modified: '2026-10-25'
name: Dune Analytics
nav: Providers
network: true
overview: 'Dune Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Data, Analytics, and Cryptocurrency.


  The Dune Analytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dune Analytics'' developer surface includes getting-started guide, CLI, changelog, authentication, documentation, API reference, pricing, and 34 more developer resources.'
plans:
- name: Dune Analytics Plans Pricing
  plan_count: 1
  slug: duneanalytics-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Dune Analytics Rate Limits
  slug: duneanalytics-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Dune Analytics API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: duneanalytics-com-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.94
  coverage:
    artifact_dirs: 37
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 55.8
    discoverability: 76.7
    operational_transparency: 66.7
  previous_composite: 53.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duneanalytics-com/duneanalytics-com-2026-11-03T131118.png
security:
- kind: authentication
  name: Dune Analytics Authentication
  slug: duneanalytics-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dune Analytics Domain Security
  slug: duneanalytics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: duneanalytics-com
tags:
- Company
- Blockchain
- Data
- Analytics
- Cryptocurrency
website: https://duneanalytics.com
---
