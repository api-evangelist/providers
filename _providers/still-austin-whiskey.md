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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/still-austin-whiskey/llms/still-austin-whiskey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/still-austin-whiskey-llms.txt
- group: agent
  href: https://artifacts.apis.io/still-austin-whiskey/well-known/still-austin-whiskey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/still-austin-whiskey-well-known.yml
- group: other
  href: https://artifacts.apis.io/still-austin-whiskey/hosts/still-austin-whiskey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/still-austin-whiskey-hosts.yml
- group: other
  href: https://artifacts.apis.io/still-austin-whiskey/vendors/still-austin-whiskey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/still-austin-whiskey-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stillaustin.com/terms-of-sale
- group: start
  title: ''
  type: SignUp
  url: https://www.stillaustin.com/register/the-order-of-nancy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stillaustin.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.stillaustin.com/blog
- group: auth
  href: https://artifacts.apis.io/still-austin-whiskey/security/still-austin-whiskey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/still-austin-whiskey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stillaustin.com
created: '2026-12-18'
description: Still Austin Whiskey Co. is a grain‑to‑glass distillery based in Austin, Texas. Founded to craft small‑batch, handcrafted whiskey, gin, and cocktails, the company offers tours, tastings, and a retail shop. Their focus is on locally sourced grains, traditional copper‑pot distillation, and sustainable practices, delivering a unique Texas spirit experience to locals and visitors alike. The brand emphasizes community engagement, education about the distillation process, and a commitment to quality and flavor innovation.
image: https://cdn.prod.website-files.com/653d3f29deea6f44f72021a7/65aece0ab71977eb24ca3c53_StillAustinWhiskeymetaimage.webp
layout: provider
modified: '2026-12-18'
name: Still Austin Whiskey
nav: Providers
network: true
overview: 'Still Austin Whiskey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Distillery, Whiskey, Austin, and Texas.


  Still Austin Whiskey''s developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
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
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Still Austin Whiskey Domain Security
  slug: still-austin-whiskey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: still-austin-whiskey
tags:
- Company
- Distillery
- Whiskey
- Austin
- Texas
website: https://stillaustin.com
---
