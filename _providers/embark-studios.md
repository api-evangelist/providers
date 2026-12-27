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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/embark-studios/llms/embark-studios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embark-studios-llms.txt
- group: agent
  href: https://artifacts.apis.io/embark-studios/well-known/embark-studios-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embark-studios-well-known.yml
- group: other
  href: https://artifacts.apis.io/embark-studios/hosts/embark-studios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embark-studios-hosts.yml
- group: other
  href: https://artifacts.apis.io/embark-studios/vendors/embark-studios-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embark-studios-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.embark-studios.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.embark-studios.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.embark-studios.com/press
- group: auth
  href: https://artifacts.apis.io/embark-studios/security/embark-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embark-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.embark-studios.com/
- group: company
  title: ''
  type: Blog
  url: https://www.embark-studios.com/blog
- group: other
  href: https://artifacts.apis.io/embark-studios/privacy/embark-studios-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/embark-studios-privacy-policy.yml
coverage:
  checked: '2026-10-15'
  detail: Embark Studios' website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://embark-studios.com/
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Embark Studios is a Swedish game development studio creating innovative multiplayer experiences. Their flagship titles include The Finals, a free‑to‑play dynamic shooter, and ARC Raiders, a multiplayer extraction adventure. The company focuses on cutting‑edge technology, community‑driven design, and immersive worlds, aiming to push the boundaries of interactive entertainment.
image: http://static1.squarespace.com/static/60dc7ac5f8d9650eee1d12c4/t/61b2260a16a89738079b4cf2/1788894380074/channel_banner_2560x1440_youtube.jpg?format=1500w
layout: provider
modified: '2026-10-14'
name: Embark Studios
nav: Providers
network: true
overview: 'Embark Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Multiplayer, Sweden, and Innovation.


  Embark Studios'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 11.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/embark-studios/embark-studios-2026-11-03T131447.png
security:
- kind: domain-security
  name: Embark Studios Domain Security
  slug: embark-studios-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: embark-studios
tags:
- Company
- Gaming
- Multiplayer
- Sweden
- Innovation
website: https://www.embark-studios.com/
---
