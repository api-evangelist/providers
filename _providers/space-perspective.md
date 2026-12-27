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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/space-perspective/hosts/space-perspective-hosts.yml
  title: ''
  type: Hosts
  url: hosts/space-perspective-hosts.yml
- group: other
  href: https://artifacts.apis.io/space-perspective/vendors/space-perspective-vendors.yml
  title: ''
  type: Vendors
  url: vendors/space-perspective-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spaceperspective
- group: auth
  href: https://artifacts.apis.io/space-perspective/security/space-perspective-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/space-perspective-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spaceperspective.com
- group: start
  title: ''
  type: GettingStarted
  url: https://spaceperspective.com/experience/
- group: operate
  title: ''
  type: Support
  url: https://spaceperspective.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spaceperspective.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spaceperspective.com/terms-and-conditions/
coverage:
  checked: '2026-12-18'
  detail: Space Perspective provides a tourism service and does not expose a public API surface.
  evidence:
  - status: 0
    url: https://api.spaceperspective.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Space Perspective offers commercial suborbital spaceflight experiences, operating the Spaceship Neptune capsule to take passengers to the edge of space. Based in Titusville, Florida, the company emphasizes safety, carbon neutrality, and luxury amenities such as a space lounge with Wi‑Fi, fine dining, and panoramic windows. Their mission blends tourism with scientific outreach, partnering with aerospace experts and high‑profile brands to make space accessible while delivering a transformative view of Earth.
layout: provider
modified: '2026-12-17'
name: Space Perspective
nav: Providers
network: true
overview: 'Space Perspective is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spaceflight, Tourism, Luxury, and Carbon Neutral.


  Space Perspective''s developer surface includes getting-started guide, support, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance: null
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
security:
- kind: domain-security
  name: Space Perspective Domain Security
  slug: space-perspective-domain-security
  summary_line: TLSv1.3 · HSTS
slug: space-perspective
tags:
- Company
- Spaceflight
- Tourism
- Luxury
- Carbon Neutral
website: https://spaceperspective.com
---
