---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/nyman-media/rate-limits/nyman-media-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nyman-media-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nyman-media/plans/nyman-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyman-media-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/nyman-media/authentication/nyman-media-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nyman-media-authentication.yml
- group: design
  href: https://artifacts.apis.io/nyman-media/conformance/nyman-media-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nyman-media-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nyman-media/llms/nyman-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyman-media-llms.txt
- group: agent
  href: https://artifacts.apis.io/nyman-media/well-known/nyman-media-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nyman-media-well-known.yml
- group: other
  href: https://artifacts.apis.io/nyman-media/hosts/nyman-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nyman-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyman-media/vendors/nyman-media-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nyman-media-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.nyman.media/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://app.nyman.media/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://app.nyman.media/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/nyman-media/security/nyman-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyman-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nyman.media/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nyman.media/guides
- group: company
  title: ''
  type: Blog
  url: https://www.nyman.media/editorial
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nyman.media/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.nyman.media/about
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://app.nyman.media/docs/api/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Nyman Media is a fractional Chief Marketing Officer (CMO) firm that embeds senior marketing operators within technology companies to drive growth. Leveraging AI‑readiness audits, generative engine optimization, and strategic marketing leadership, the company helps tech firms improve acquisition, retention, and AI‑driven discoverability. Founded by Lars Nyman, the firm serves venture‑backed scale‑ups, PE‑backed portfolios, and enterprise GTM teams, offering retainer‑based, embedded leadership rather than episodic consulting.
image: https://www.nyman.media/opengraph-image
json_schemas:
- name: PostApiV1AuditsRequest
  property_count: 1
  slug: nyman-media-post-api-v1-audits-request
- name: PostApiV1AuditsResponse
  property_count: 5
  slug: nyman-media-post-api-v1-audits-response
- name: PostApiV1FixesRequest
  property_count: 8
  slug: nyman-media-post-api-v1-fixes-request
- name: PostApiV1FixesResponse
  property_count: 8
  slug: nyman-media-post-api-v1-fixes-response
jsonld:
- class_count: 4
  name: Nyman Media Context
  property_count: 20
  slug: nyman-media-context
layout: provider
modified: '2026-11-20'
name: Nyman Media
nav: Providers
network: true
overview: 'Nyman Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Fractional CMO, Artificial Intelligence, Technology, and Growth.


  The Nyman Media catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nyman Media''s developer surface includes authentication, pricing, API reference, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Nyman Media Plans Pricing
  plan_count: 3
  slug: nyman-media-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Nyman Media Rate Limits
  slug: nyman-media-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Nyman Media API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: nyman-media-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 34.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.69
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 12.7
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nyman Media Authentication
  slug: nyman-media-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nyman Media Domain Security
  slug: nyman-media-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nyman-media
tags:
- Marketing
- Fractional CMO
- Artificial Intelligence
- Technology
- Growth
website: https://www.nyman.media/
---
