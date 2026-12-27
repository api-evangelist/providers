---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lyka95f8/well-known/lyka95f8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyka95f8-well-known.yml
- group: other
  href: https://artifacts.apis.io/lyka95f8/hosts/lyka95f8-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lyka95f8-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyka95f8/vendors/lyka95f8-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lyka95f8-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.lyka.com.au/hc/en-gb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyka.com.au/privacy-and-terms
- group: start
  title: ''
  type: GettingStarted
  url: https://lyka.com.au/get-started
- group: company
  title: ''
  type: Blog
  url: https://lyka.com.au/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.lyka.com.au/
- group: auth
  href: https://artifacts.apis.io/lyka95f8/security/lyka95f8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyka95f8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyka.com.au
coverage:
  checked: '2026-12-19'
  detail: Lyka provides pet‑food subscription services and has no software API surface.
  evidence:
  - status: 200
    url: https://lyka.com.au
  reason: not-a-software-company
  state: none
created: '2026-12-06'
description: Lyka is an Australian pet‑food company delivering fresh, vet‑formulated dog food directly to customers’ doors. Founded to improve canine health, Lyka creates nutritionally balanced meals using high‑quality ingredients, customized portion sizes, and a subscription model that ensures regular deliveries. The brand emphasizes transparency, sustainability, and science‑backed nutrition, offering customers detailed ingredient information and health benefits. Lyka’s platform includes an online store, subscription management, and a blog with pet‑care advice, reflecting its mission to make premium dog nutrition accessible and convenient.
image: https://lyka.com.au/opengraph.jpg
layout: provider
modified: '2026-12-06'
name: Lyka
nav: Providers
network: true
overview: 'Lyka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pet Food, Subscription, Australian, Veterinary Nutrition, and E-Commerce.


  Lyka''s developer surface includes support, getting-started guide, engineering blog, documentation, and 6 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 12.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lyka95f8/lyka95f8-2026-12-08T225619.png
security:
- kind: domain-security
  name: Lyka Domain Security
  slug: lyka95f8-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lyka95f8
tags:
- Pet Food
- Subscription
- Australian
- Veterinary Nutrition
- E-Commerce
website: https://lyka.com.au
---
