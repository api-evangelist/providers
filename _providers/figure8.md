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
  href: https://artifacts.apis.io/figure8/well-known/figure8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/figure8-well-known.yml
- group: other
  href: https://artifacts.apis.io/figure8/hosts/figure8-hosts.yml
  title: ''
  type: Hosts
  url: hosts/figure8-hosts.yml
- group: other
  href: https://artifacts.apis.io/figure8/vendors/figure8-vendors.yml
  title: ''
  type: Vendors
  url: vendors/figure8-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.museumoficecream.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.museumoficecream.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.museumoficecream.com/press/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.instagram.com/
- group: auth
  href: https://artifacts.apis.io/figure8/security/figure8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figure8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.museumoficecream.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tickets.museumoficecream.com/
- group: company
  title: ''
  type: Blog
  url: https://www.museumoficecream.com/blog/
- group: company
  title: ''
  type: SocialInstagram
  url: https://www.instagram.com/museumoficecream/
- group: other
  title: ''
  type: SocialTikTok
  url: https://www.tiktok.com/@museumoficecream
- group: company
  title: ''
  type: SocialFacebook
  url: https://www.facebook.com/museumoficecream
- group: other
  title: ''
  type: SocialPinterest
  url: https://www.pinterest.com/museumoficecream/
coverage:
  checked: '2026-12-01'
  detail: The Museum of Ice Cream provides documentation but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://www.museumoficecream.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: The Museum of Ice Cream is an immersive, interactive art experience that blends whimsical installations, themed rooms, and a love of frozen treats to create a playful, Instagram‑friendly destination. Visitors explore colorful, larger‑than‑life ice‑cream sculptures, taste unique flavors, and engage with seasonal pop‑ups across multiple U.S. and international locations. The brand extends its experience online through ticketing, merchandise, and a vibrant social media presence, reflecting its mission to bring joy and creativity to audiences of all ages.
image: https://www.museumoficecream.com/wp-content/uploads/unlimited_elements/arrow_svg.svg
layout: provider
modified: '2026-12-01'
name: Museum of Ice Cream
nav: Providers
network: true
overview: 'Museum of Ice Cream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Museums and Retail.


  Museum of Ice Cream''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Museum of Ice Cream Domain Security
  slug: figure8-domain-security
  summary_line: TLSv1.3 · DMARC
slug: figure8
tags:
- Museums
- Retail
website: https://www.museumoficecream.com/
---
