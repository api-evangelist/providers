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
- group: design
  href: https://artifacts.apis.io/l-acoustics/conformance/l-acoustics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/l-acoustics-conformance.yml
- group: other
  href: https://artifacts.apis.io/l-acoustics/hosts/l-acoustics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/l-acoustics-hosts.yml
- group: build
  href: https://artifacts.apis.io/l-acoustics/packages/l-acoustics-packages.yml
  title: ''
  type: SDKs
  url: packages/l-acoustics-packages.yml
- group: build
  href: https://artifacts.apis.io/l-acoustics/packages/l-acoustics-packages.yml
  title: ''
  type: Packages
  url: packages/l-acoustics-packages.yml
- group: auth
  href: https://artifacts.apis.io/l-acoustics/security/l-acoustics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/l-acoustics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://l-acoustics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.l-acoustics.com/documentation-center/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/L-Acoustics
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://l-acoustics.com/privacy-notice/
- group: company
  title: ''
  type: Blog
  url: https://www.l-acoustics.com/the-art-of-sound/journal/
- group: operate
  title: ''
  type: Support
  url: https://www.l-acoustics.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/l-acoustics
coverage:
  checked: '2026-11-24'
  detail: L-Acoustics sells loudspeaker and spatial-audio hardware whose third-party control is device-level (OSC, HTTP control platforms, AVDECC/Milan via its open-source avdecc library); no web API, OpenAPI or developer portal is published on l-acoustics.com or its hosts.
  evidence:
  - status: 200
    url: https://www.l-acoustics.com/documentation-center/
  - status: 200
    url: https://www.l-acoustics.com/products/l-isa-controller/
  - status: 200
    url: https://github.com/L-Acoustics
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: L-Acoustics is a French professional audio company that designs loudspeaker systems, amplified controllers, L-ISA immersive spatial audio processors and the software that drives them (Soundvision, LA Network Manager, L-ISA Controller). It publishes no public web API; its third-party control surfaces are device protocols (OSC, HTTP-based control platforms, Q-SYS/Crestron, PosiStageNet, Milan-AVB) and open-source AVDECC (IEEE 1722.1) libraries on GitHub.
image: https://www.l-acoustics.com/wp-content/uploads/2024/05/a10-focus-banner-4.png
layout: provider
modified: '2026-11-24'
name: L-Acoustics
nav: Providers
network: true
overview: 'L-Acoustics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audio, Professional Audio, Loudspeakers, and Spatial Audio.


  L-Acoustics'' developer surface includes documentation, engineering blog, support, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 13.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/l-acoustics/l-acoustics-2026-12-08T223731.png
security:
- kind: domain-security
  name: L-Acoustics Domain Security
  slug: l-acoustics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: l-acoustics
tags:
- Company
- Audio
- Professional Audio
- Loudspeakers
- Spatial Audio
- AVB
- Hardware
website: https://l-acoustics.com/
---
