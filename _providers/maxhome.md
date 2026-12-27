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
  href: https://artifacts.apis.io/maxhome/hosts/maxhome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxhome-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renuityhome.com/terms-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.renuityhome.com/client-setup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renuityhome.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://renuityhome.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://renuityhome.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://renuityhome.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.renuityhome.com/
- group: auth
  href: https://artifacts.apis.io/maxhome/security/maxhome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxhome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renuityhome.com/about-us/our-brands/maxhome/?from=maxhome.com
coverage:
  checked: '2026-12-15'
  detail: No public API contracts found; the site is a consumer‑facing home‑improvement brand with no developer portal.
  evidence:
  - status: 200
    url: https://dev.renuityhome.com/
  reason: tenant-only
  state: none
created: '2026-12-15'
description: MaxHome, now part of Renuity, is a regional home remodeling brand specializing in bathroom, window, and floor coating services. With a legacy of quality craftsmanship, MaxHome continues to offer energy‑efficient windows, custom showers, bathtubs, and durable floor coatings across the Gulf Coast and beyond. The brand maintains its warranties and local teams under the Renuity umbrella, ensuring trusted service and expanded product options for homeowners.
layout: provider
modified: '2026-12-15'
name: MaxHome
nav: Providers
network: true
overview: 'MaxHome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Remodeling, Bathroom, Windows, Floor Coatings, and Gulf Coast.


  MaxHome''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 12.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MaxHome Domain Security
  slug: maxhome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maxhome
tags:
- Home Remodeling
- Bathroom
- Windows
- Floor Coatings
- Gulf Coast
website: https://renuityhome.com/about-us/our-brands/maxhome/?from=maxhome.com
---
