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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for The Hill Kinabalu hospitality services, as documented in the Guides section.
  name: The Hill Kinabalu API
  slug: the-hill-kinabalu-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/thehillkinabalu-com/plans/thehillkinabalu-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thehillkinabalu-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/thehillkinabalu-com/llms/thehillkinabalu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thehillkinabalu-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thehillkinabalu-com/hosts/thehillkinabalu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thehillkinabalu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thehillkinabalu-com/vendors/thehillkinabalu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thehillkinabalu-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.instagram.com/
- group: auth
  href: https://artifacts.apis.io/thehillkinabalu-com/security/thehillkinabalu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thehillkinabalu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thehillkinabalu.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thehillkinabalu.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://wa.me/60193195997
- group: other
  title: ''
  type: SocialMedia
  url: https://www.facebook.com/thehillkinabalu
- group: other
  title: ''
  type: SocialMedia
  url: https://www.instagram.com/thehillkinabalu
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered via JavaScript, preventing automated extraction of machine‑readable specs.
  evidence:
  - status: 200
    url: https://thehillkinabalu.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: The Hill Kinabalu is a boutique mountain‑stay hospitality business located in Kundasang, near Mount Kinabalu in Sabah, Malaysia. It offers a range of accommodation options from private rooms to family suites, event spaces for weddings and group stays, and on‑site dining at the Terrace Café. Guests can book directly through the website, which provides detailed information on rooms, special offers, and local outdoor activities. The site also includes a privacy policy and contact options via WhatsApp.
image: https://firebasestorage.googleapis.com/v0/b/the-hill-kinabalu.appspot.com/o/events%2Flanding-page-v2%2Fmount-k-drone-optim.jpg?alt=media
layout: provider
modified: '2026-11-25'
name: The Hill Kinabalu
nav: Providers
network: true
overview: 'The Hill Kinabalu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Accommodation, Malaysia, Tourism, and Mountain Stay.


  The Hill Kinabalu''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: The Hill Kinabalu Plans Pricing
  plan_count: 3
  slug: thehillkinabalu-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Hill Kinabalu Domain Security
  slug: thehillkinabalu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thehillkinabalu-com
tags:
- Hospitality
- Accommodation
- Malaysia
- Tourism
- Mountain Stay
website: https://thehillkinabalu.com/
---
