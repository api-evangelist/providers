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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/dance/security/dance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dance-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://dance.co/vulnerability-reporting
- group: auth
  href: https://artifacts.apis.io/dance/security/dance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dance/well-known/dance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dance-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dance/well-known/dance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dance-security.txt
- group: company
  title: ''
  type: Website
  url: https://dance.co
- group: company
  title: ''
  type: Blog
  url: https://dance.co/blog
- group: operate
  title: ''
  type: Support
  url: https://help.dance.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dance.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dance.co/legal
- group: commercial
  title: ''
  type: Pricing
  url: https://dance.co/ebike
- group: other
  href: https://artifacts.apis.io/dance/privacy/dance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dance-privacy-policy.yml
created: '2026-07-17'
description: Dance is a Berlin-based electric mobility subscription company that offers e-bikes and e-mopeds as an all-in-one monthly subscription. A single fixed monthly fee bundles the vehicle together with on-demand repairs and maintenance, fast replacements, and theft protection, so members can ride without owning or servicing the hardware themselves. Dance operates in Berlin, Hamburg, and Paris, with product lines including the Dance One and Dance One Step e-bikes and the Dance Moped. Founded in 2020 by SoundCloud co-founders Alexander Ljung and Eric Quidenus-Wahlforss with Jimdo co-founder Christian Springub, Dance is a consumer-facing, app-based service backed by HV Capital. It does not currently publish a public developer API; this profile captures the company's public web, help, and security surface.
image: https://dance.co/social.jpg
layout: provider
modified: '2026-07-18'
name: Dance
nav: Providers
network: true
overview: 'Dance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Mobility, Micromobility, and E-Bikes.


  Dance''s developer surface includes engineering blog, support, pricing, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dance/dance-2026-07-25T211153.png
security:
- kind: domain-security
  name: Dance Domain Security
  slug: dance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dance Vulnerability Disclosure
  slug: dance-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dance
tags:
- Company
- Consumer
- Mobility
- Micromobility
- E-Bikes
- Subscription
- Transportation
- Electric Vehicles
- Berlin
website: https://dance.co
---
