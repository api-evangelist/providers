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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hotker-ai/llms/hotker-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotker-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hotker-ai/hosts/hotker-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotker-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotker-ai/vendors/hotker-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotker-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotker.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotker.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://hotker.ai/guides/ai-connect
- group: auth
  href: https://artifacts.apis.io/hotker-ai/security/hotker-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotker-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotker.ai/
- group: company
  title: ''
  type: Blog
  url: https://hotker.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hotker.ai/partner-join
coverage:
  checked: '2026-11-11'
  detail: The provider's documentation site returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://hotker.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HOTKER (주식회사 핫커) operates a price comparison platform for products and smartphones in South Korea. It provides detailed cost breakdowns, contract terms, and 24‑month total cost estimates for mobile plans and other goods, helping consumers make informed purchasing decisions. The service includes product listings, price comparisons, community Q&A, and a blog with buying guides.
image: https://hotker.ai/hotker-og.png
layout: provider
modified: '2026-11-11'
name: HOTKER
nav: Providers
network: true
overview: 'HOTKER is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Price Comparison, Consumer Tech, South Korea, and E-Commerce.


  HOTKER''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotker-ai/hotker-ai-2026-12-08T215123.png
security:
- kind: domain-security
  name: HOTKER Domain Security
  slug: hotker-ai-domain-security
  summary_line: TLSv1.3
slug: hotker-ai
tags:
- Company
- Price Comparison
- Consumer Tech
- South Korea
- E-Commerce
website: https://hotker.ai/
---
