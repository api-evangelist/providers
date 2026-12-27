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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: OpenCapital Agentic Access
  operation_count: 50
  slug: opencapital-sh-agentic-access
  summary_line: 50 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.opencapital.sh/v1
  baseurl_source: declared
  description: The Business profiles API from OpenCapital — 3 operation(s) for business profiles.
  name: OpenCapital Business profiles API
  slug: opencapital-sh-business-profiles-api
- baseURL: https://api.opencapital.sh/v1
  baseurl_source: declared
  description: The Companies API from OpenCapital — 5 operation(s) for companies.
  name: OpenCapital Companies API
  slug: opencapital-sh-companies-api
- baseURL: https://api.opencapital.sh/v1
  baseurl_source: declared
  description: The Filings API from OpenCapital — 13 operation(s) for filings.
  name: OpenCapital Filings API
  slug: opencapital-sh-filings-api
- baseURL: https://api.opencapital.sh/v1
  baseurl_source: declared
  description: The Metrics and segments API from OpenCapital — 16 operation(s) for metrics and segments.
  name: OpenCapital Metrics and segments API
  slug: opencapital-sh-metrics-and-segments-api
- baseURL: https://api.opencapital.sh/v1
  baseurl_source: declared
  description: The Reported earnings API from OpenCapital — 1 operation(s) for reported earnings.
  name: OpenCapital Reported earnings API
  slug: opencapital-sh-reported-earnings-api
- baseURL: https://api.opencapital.sh/v1
  baseurl_source: declared
  description: The Screening API from OpenCapital — 12 operation(s) for screening.
  name: OpenCapital Screening API
  slug: opencapital-sh-screening-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/opencapital-sh/capabilities/opencapital-sh-capability-edges.yml
  title: OpenCapital Business Capability Map
  type: CapabilityMap
  url: capabilities/opencapital-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opencapital-sh/agentic-access/opencapital-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencapital-sh-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/opencapital-sh/plans/opencapital-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencapital-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opencapital-sh/rules/opencapital-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/opencapital-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/opencapital-sh/json-ld/opencapital-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opencapital-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/opencapital-sh/vocabulary/opencapital-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opencapital-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opencapital-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opencapital-sh/data-model/opencapital-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opencapital-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/opencapital-sh/errors/opencapital-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opencapital-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opencapital-sh/conformance/opencapital-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencapital-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencapital-sh/llms/opencapital-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencapital-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencapital-sh/well-known/opencapital-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencapital-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencapital-sh/hosts/opencapital-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opencapital-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/opencapital-sh/vendors/opencapital-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opencapital-sh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opencapital-sh/authentication/opencapital-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencapital-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opencapital-sh/security/opencapital-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencapital-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opencapital.sh/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opencapital.sh/pricing
created: '2026-11-19'
description: OpenCapital provides a platform for accessing earnings, financial metrics, and SEC filings for public companies. Users can explore company financials, view detailed filings, and use AI tools for analysis. The service aggregates data from SEC filings and offers dashboards, watchlists, and charting tools to help investors and analysts understand company performance.
json_schemas:
- name: BusinessCompetitors
  property_count: 2
  slug: opencapital-sh-business-competitors
- name: BusinessProfile
  property_count: 17
  slug: opencapital-sh-business-profile
- name: CompanyIdentity
  property_count: 20
  slug: opencapital-sh-company-identity
- name: CompanyList
  property_count: 4
  slug: opencapital-sh-company-list
- name: CompanyLookup
  property_count: 1
  slug: opencapital-sh-company-lookup
- name: MarketCapSeries
  property_count: 5
  slug: opencapital-sh-market-cap-series
jsonld:
- class_count: 8
  name: Opencapital Sh Context
  property_count: 48
  slug: opencapital-sh-context
layout: provider
modified: '2026-11-19'
name: OpenCapital
nav: Providers
network: true
overview: 'OpenCapital publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Business profiles API, Companies API, Filings API, and 3 more. Tagged areas include SEC Filings, Financial Data, Earnings, and Company screener.


  The OpenCapital catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenCapital''s developer surface includes authentication, pricing, and 16 more developer resources.'
plans:
- name: OpenCapital Plans Pricing
  plan_count: 2
  slug: opencapital-sh-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: OpenCapital API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 4
  slug: opencapital-sh-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 13.4
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenCapital Authentication
  slug: opencapital-sh-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OpenCapital Domain Security
  slug: opencapital-sh-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: opencapital-sh-metrics-time-series
  slug: opencapital-sh-metrics-time-series
  url: https://artifacts.apis.io/opencapital-sh/skills/opencapital-sh-metrics-time-series.md
- name: opencapital-sh-retrieve-filing
  slug: opencapital-sh-retrieve-filing
  url: https://artifacts.apis.io/opencapital-sh/skills/opencapital-sh-retrieve-filing.md
slug: opencapital-sh
tags:
- SEC Filings
- Financial Data
- Earnings
- Company screener
website: https://www.opencapital.sh/
---
