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
- group: auth
  href: https://artifacts.apis.io/forterra/security/forterra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forterra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.forterra.com
- group: company
  title: ''
  type: About
  url: https://www.forterra.com/about
- group: other
  title: ''
  type: Products
  url: https://www.forterra.com/platforms
- group: company
  title: ''
  type: Blog
  url: https://www.forterra.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.forterra.com/careers
- group: operate
  title: ''
  type: Support
  url: https://www.forterra.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forterra.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forterra.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forterra-autonomy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ForterraDrive
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCyZV0C2_hSBInPsiIX46O0Q
- group: commercial
  href: https://artifacts.apis.io/forterra/terms/forterra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forterra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forterra/privacy/forterra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forterra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forterra/eligibility/forterra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forterra-eligibility.yml
created: '2026-07-17'
description: Forterra is a defense autonomy company headquartered in Clarksburg, Maryland, that builds combat-proven autonomous mission systems for ground operations in contested, GPS-denied, off-road environments. Founded in 2002 as Robotic Research and rebranded as Forterra, it retrofits existing military and commercial vehicles with self-driving capability through its AutoDrive autonomous driving system, the TerraLink modular vehicle-management and command-and-control platform, and the OASIS open architecture that lets the government and third-party developers add sensors, effectors, and payloads without vendor lock-in. Additional offerings span resilient communications, sensing, and ruggedized edge-compute hardware. The company is backed by SoftBank Vision Fund 2 and Enlightenment Capital and supplies autonomy to multiple active U.S. Department of Defense programs. Forterra does not publish a public developer API, SDKs, or self-service developer portal; its systems are delivered as government
  and defense-integration programs.
image: https://cdn.prod.website-files.com/6a2e49a3a109c22251c539d3/6a3ed519bbab66289245e708_open-graph.png
layout: provider
modified: '2026-07-19'
name: Forterra
nav: Providers
network: true
overview: 'Forterra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Autonomous Vehicles, Defense, and Robotics.


  Forterra''s developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forterra/forterra-2026-07-25T215007.png
security:
- kind: domain-security
  name: Forterra Domain Security
  slug: forterra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forterra
tags:
- Company
- Transportation
- Autonomous Vehicles
- Defense
- Robotics
- Autonomy
- Edge Computing
- National Security
website: https://www.forterra.com
---
