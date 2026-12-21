---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://api.findticker.com
  baseurl_source: declared
  description: 'Ticker API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Ticker API
  slug: findticker-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/findticker-com/plans/findticker-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findticker-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/findticker-com/rules/findticker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/findticker-com-rules.yml
- group: design
  href: https://artifacts.apis.io/findticker-com/json-ld/findticker-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/findticker-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/findticker-com/vocabulary/findticker-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findticker-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/findticker-com/data-model/findticker-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/findticker-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/findticker-com/cli/findticker-com-cli.yml
  title: ''
  type: CLI
  url: cli/findticker-com-cli.yml
- group: design
  href: https://artifacts.apis.io/findticker-com/conformance/findticker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findticker-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findticker-com/llms/findticker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findticker-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/findticker-com/well-known/findticker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findticker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findticker-com/hosts/findticker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findticker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findticker-com/vendors/findticker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findticker-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findticker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findticker.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://findticker.com/plans
- group: start
  title: ''
  type: Login
  url: https://findticker.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://findticker.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://findticker.com/docs/api/reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.findticker.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.findticker.com</span
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FindTicker
- group: auth
  href: https://artifacts.apis.io/findticker-com/security/findticker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findticker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findticker.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/findticker/ticker-skills
coverage:
  checked: '2026-11-08'
  detail: API reference redirects to login page requiring authentication, preventing access to any contract.
  evidence:
  - status: 307
    url: https://findticker.com/docs/api/reference
  reason: auth-required
  state: gated
created: '2026-11-08'
description: Ticker provides comprehensive primary and resale ticket market data via a public API. It aggregates live event pricing, historical price trends, inventory levels, and market activity across multiple ticket marketplaces, offering developers real-time and historical insights for building ticketing applications, analytics, and AI integrations. The platform is built by software engineers with deep experience in ticket sales, aiming to democratize access to ticket market intelligence.
image: https://findticker.com/opengraph-image?1c3f9e2483235e0d
json_schemas:
- name: PostApiFeedV1EventsAnalyticsRequest
  property_count: 1
  slug: findticker-com-post-api-feed-v1-events-analytics-request
- name: PostApiFeedV1EventsAnalyticsResponse
  property_count: 2
  slug: findticker-com-post-api-feed-v1-events-analytics-response
jsonld:
- class_count: 2
  name: Findticker Com Context
  property_count: 3
  slug: findticker-com-context
layout: provider
modified: '2026-11-08'
name: Ticker
nav: Providers
network: true
overview: 'Ticker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Market Data, Event, and Resale.


  The Ticker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ticker''s developer surface includes CLI, pricing, engineering blog, API reference, documentation, and 18 more developer resources.'
plans:
- name: Ticker Plans Pricing
  plan_count: 3
  slug: findticker-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Ticker API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: findticker-com-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 36.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.0
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 37.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ticker Domain Security
  slug: findticker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findticker-com
tags:
- Company
- Ticketing
- Market Data
- Event
- Resale
website: https://findticker.com/
---
