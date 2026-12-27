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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/ramelius-resources/hosts/ramelius-resources-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ramelius-resources-hosts.yml
- group: other
  href: https://artifacts.apis.io/ramelius-resources/vendors/ramelius-resources-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ramelius-resources-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ramelius-resources/security/ramelius-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ramelius-resources-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rameliusresources.com.au/
- group: company
  title: ''
  type: About
  url: https://www.rameliusresources.com.au/about-us/
- group: company
  title: ''
  type: Investors
  url: https://www.rameliusresources.com.au/investors/
- group: operate
  title: ''
  type: Support
  url: https://www.rameliusresources.com.au/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rameliusresources.com.au/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ramelius-resources-limited/
- group: other
  href: https://artifacts.apis.io/ramelius-resources/privacy/ramelius-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ramelius-resources-privacy-policy.yml
created: '2026-10-22'
description: Ramelius Resources Limited is an ASX-100 Australian gold producer that describes itself as "a sustainable gold producer that safely delivers superior value for stakeholders." Its Western Australian assets include the Mt Magnet Hub (Dalgaranga, Cue, Galaxy, Penny, Eridanus), the Edna May Mine and the Rebecca-Roe Project. The company website (rameliusresources.com.au) covers investors, sustainability, careers and suppliers; it publishes no developer portal, public API or API documentation.
image: https://www.rameliusresources.com.au/wp-content/uploads/2026/01/cue_image05.jpg
layout: provider
modified: '2026-10-22'
name: Ramelius Resources
nav: Providers
network: true
overview: 'Ramelius Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gold Mining, Mining, Natural Resources, and Western Australia.


  Ramelius Resources'' developer surface includes support and 9 more developer resources.'
plans:
- name: Ramelius Resources Plans Pricing
  plan_count: 0
  slug: ramelius-resources-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Ramelius Resources Rate Limits
  slug: ramelius-resources-rate-limits
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ramelius-resources/ramelius-resources-2026-11-03T141920.png
security:
- kind: domain-security
  name: Ramelius Resources Domain Security
  slug: ramelius-resources-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ramelius-resources
tags:
- Company
- Gold Mining
- Mining
- Natural Resources
- Western Australia
- ASX
website: https://www.rameliusresources.com.au/
---
