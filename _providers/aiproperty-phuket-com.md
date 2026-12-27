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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aiproperty-phuket-com/llms/aiproperty-phuket-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiproperty-phuket-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiproperty-phuket-com/well-known/aiproperty-phuket-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiproperty-phuket-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiproperty-phuket-com/hosts/aiproperty-phuket-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiproperty-phuket-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiproperty-phuket-com/vendors/aiproperty-phuket-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiproperty-phuket-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiproperty-phuket.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aiproperty-phuket.com/developers
- group: auth
  href: https://artifacts.apis.io/aiproperty-phuket-com/security/aiproperty-phuket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiproperty-phuket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiproperty-phuket.com/
- group: other
  href: https://artifacts.apis.io/aiproperty-phuket-com/privacy/aiproperty-phuket-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiproperty-phuket-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: Developer portal pages are rendered via Next.js JavaScript, providing no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://aiproperty-phuket.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AIProperty is a real-estate platform focused on properties in Phuket, Thailand, offering condos, villas, apartments and other residential listings for sale and rent. The site provides detailed property information, market guides, investment advice, and tools for currency conversion, catering to both local and international buyers.
image: https://aiproperty-phuket.com/og-default.jpg
layout: provider
modified: '2026-11-01'
name: AIProperty
nav: Providers
network: true
overview: AIProperty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property Listings, Thailand, Phuket, and Real Estate Marketplace.
random_paper: 9
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiproperty-phuket-com/aiproperty-phuket-com-2026-12-08T092308.png
security:
- kind: domain-security
  name: AIProperty Domain Security
  slug: aiproperty-phuket-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aiproperty-phuket-com
tags:
- Real Estate
- Property Listings
- Thailand
- Phuket
- Real Estate Marketplace
website: https://aiproperty-phuket.com/
---
