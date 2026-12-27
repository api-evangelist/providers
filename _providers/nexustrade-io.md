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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 35.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for NexusTrade platform offering trading, research, and automation capabilities.
  name: NexusTrade API
  slug: nexustrade-api
- description: 'NexusTrade API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NexusTrade API
  slug: nexustrade-io-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/nexustrade-io/plans/nexustrade-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexustrade-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexustrade-io/rules/nexustrade-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nexustrade-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nexustrade-io/json-ld/nexustrade-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexustrade-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexustrade-io/vocabulary/nexustrade-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexustrade-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nexustrade-io/data-model/nexustrade-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexustrade-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexustrade-io/conventions/nexustrade-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nexustrade-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexustrade-io/conventions/nexustrade-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexustrade-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexustrade-io/conformance/nexustrade-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexustrade-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexustrade-io/well-known/nexustrade-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexustrade-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexustrade-io/hosts/nexustrade-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexustrade-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexustrade-io/vendors/nexustrade-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexustrade-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://nexustrade.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nexustrade.io/developers
- group: auth
  href: https://artifacts.apis.io/nexustrade-io/security/nexustrade-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexustrade-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexustrade.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nexustrade.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nexustrade.io/docs/getting-started/quick-start
- group: company
  title: ''
  type: Blog
  url: https://nexustrade.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nexustrade.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexustrade.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexustrade.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://nexustrade.io/support
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered HTML without any machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://nexustrade.io/docs/api-reference/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NexusTrade is an AI-native algorithmic trading platform that democratizes algorithmic trading for all investors. It offers research, testing, and building AI trading strategies, providing tools, templates, and a marketplace for strategies. The platform aims to make sophisticated trading accessible without deep coding expertise, supporting backtesting, live paper trading, and integration with data sources.
image: https://nexustrade.io/seo-images/square-v1/social.png?data=eyJ0aXRsZSI6Ik5leHVzVHJhZGUgfCBSZXNlYXJjaCwgVGVzdCAmIEJ1aWxkIEFJIFRyYWRpbmcgU3RyYXRlZ2llcyIsImRlc2NyaXB0aW9uIjoiQXVyb3JhIHJlc2VhcmNoZXMgeW91ciBpbnZlc3RpbmcgaWRlYSwgYmFja3Rlc3RzIHN0cmF0ZWd5IHZhcmlhbnRzLCBhbmQgdGVzdHMgdGhlIGxlYWRlcnMgb24gdW5zZWVuIGRhdGEuIFlvdSBkZWNpZGUgd2hhdCBnb2VzIGxpdmUuIiwicGF0aCI6Ii8iLCJpY29uIjoiYm90In0&sig=83cda5f9fc427b0b3fba67a4ea171b78a5a835eeb402f0f1f9abff999863fedc
json_schemas:
- name: PostApiV1NexustradeNlScreensRequest
  property_count: 1
  slug: nexustrade-io-post-api-v1-nexustrade-nl-screens-request
- name: PostApiV1NexustradeNlScreensResponse
  property_count: 1
  slug: nexustrade-io-post-api-v1-nexustrade-nl-screens-response
jsonld:
- class_count: 2
  name: Nexustrade Io Context
  property_count: 2
  slug: nexustrade-io-context
layout: provider
modified: '2026-11-19'
name: NexusTrade
nav: Providers
network: true
overview: 'NexusTrade is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Finance, Platform, and Research.


  The NexusTrade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NexusTrade''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: NexusTrade Plans Pricing
  plan_count: 4
  slug: nexustrade-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: NexusTrade Rate Limits
  slug: nexustrade-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: NexusTrade API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: nexustrade-io-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 20.6
      score: 22.5
      weight: 0.15
    base: 33.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NexusTrade Domain Security
  slug: nexustrade-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nexustrade-io
tags:
- Artificial Intelligence
- Trading
- Finance
- Platform
- Research
website: https://nexustrade.io/
---
