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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/keenon-robotics/hosts/keenon-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keenon-robotics-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.keenon.com/en/news
- group: company
  title: ''
  type: Blog
  url: https://www.keenon.com/en/stories
- group: auth
  href: https://artifacts.apis.io/keenon-robotics/security/keenon-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keenon-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keenon.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keenon.com/en/privacy_policy
- group: operate
  title: ''
  type: Support
  url: https://www.keenon.com/en/contactus
- group: other
  href: https://artifacts.apis.io/keenon-robotics/privacy/keenon-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keenon-robotics-privacy-policy.yml
coverage:
  checked: '2026-12-10'
  detail: KEENON Robotics provides hardware and service robots but publishes no public developer API or documentation.
  evidence:
  - status: 200
    url: https://www.keenon.com/
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: KEENON Robotics is a global commercial service-robotics company founded in 2010 and headquartered in Shanghai, China, designing and manufacturing autonomous service robots deployed across more than 70 countries and 600+ cities. Its product lines span catering and delivery robots (the T-series and W3), the KLEENBOT commercial floor-cleaning range (C20/C30/C40/C55), heavy-load delivery robots (S100/S300), humanoid service robots (XMAN-R1/XMAN-F1), hospital and hotel logistics solutions (including the WITMED medical line), and the Keenmow K1 domestic robot. KEENON is a hardware-and-solutions company; as of this profile it publishes no public developer API, developer portal, or OpenAPI. This record is maintained in the API Evangelist network as a company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keenon-robotics.png
layout: provider
modified: '2026-10-06'
name: KEENON Robotics
nav: Providers
network: true
overview: 'KEENON Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Robotics, Service Robots, and Automation.


  KEENON Robotics'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 8.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keenon-robotics/keenon-robotics-2026-10-11T110116.png
security:
- kind: domain-security
  name: KEENON Robotics Domain Security
  slug: keenon-robotics-domain-security
  summary_line: TLSv1.2 · DMARC
slug: keenon-robotics
tags:
- Company
- Frontier Tech
- Robotics
- Service Robots
- Automation
- Delivery Robots
- Hardware
- Embodied AI
website: https://www.keenon.com/
---
