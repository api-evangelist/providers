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
  href: https://artifacts.apis.io/silc/security/silc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/silc/llms/silc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silc-llms.txt
- group: company
  title: ''
  type: Website
  url: https://silc.com/
- group: company
  title: ''
  type: About
  url: https://silc.com/about-us/
- group: other
  title: ''
  type: Products
  url: https://silc.com/products/
- group: company
  title: ''
  type: Blog
  url: https://silc.com/press-releases/
- group: company
  title: ''
  type: BlogFeeds
  url: https://silc.com/feed/
- group: company
  title: ''
  type: News
  url: https://silc.com/silc-in-the-news/
- group: other
  title: ''
  type: Events
  url: https://silc.com/events/
- group: operate
  title: ''
  type: ContactUs
  url: https://silc.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://silc.com/join-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://silc.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silctech/
- group: other
  href: https://artifacts.apis.io/silc/privacy/silc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silc-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: SiLC Technologies is a silicon-photonics LiDAR chipmaker whose entire public web presence is a 15-page WordPress marketing site (sitemap enumerated) with no developers, docs, support, downloads or SDK page, and no docs./developer./api. subdomain in DNS; product briefs are handed out through a "Request Product Brief" sales form rather than a developer portal.
  evidence:
  - status: 404
    url: https://silc.com/developers/
  - status: 404
    url: https://silc.com/openapi.json
  - status: 404
    url: https://silc.com/.well-known/agent-card.json
  - status: 404
    url: https://silc.com/llms.txt
  - status: 200
    url: https://silc.com/wp-sitemap-posts-page-1.xml
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'SiLC Technologies is a silicon photonics company headquartered in Monrovia, California that builds integrated single-chip FMCW (frequency-modulated continuous-wave) LiDAR — coherent 4D vision systems that capture depth, instantaneous velocity via micro-Doppler, and dual-polarization intensity from one photonic chip. Its Eyeonic product family spans Eyeonic Trace Ultra (a Class 1 laser line scanner for industrial automation and inspection), Eyeonic Vista (an ultra-long-range perimeter security and counter-UAS vision system with detection beyond 2 km), and Eyeonic Edge (high-precision 4D inspection of large objects). The company sells sensors, modules and vision chips to industrial and AI robotics, perimeter security, and mobility customers. It was founded by Dr. Mehdi Asghari and is backed in part by Honda. SiLC ships hardware, not software services: as of this profile it publishes no public developer program, API, SDK, documentation portal, or machine-readable specification.'
image: https://silc.com/wp-content/uploads/2026/04/LOGO.png
layout: provider
modified: '2026-08-05'
name: SiLC
nav: Providers
network: true
overview: 'SiLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Silicon Photonics, LiDAR, Machine Vision, and Sensors.


  SiLC''s developer surface includes engineering blog, product news, and 12 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.74
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silc/silc-2026-09-02T155448.png
security:
- kind: domain-security
  name: SiLC Domain Security
  slug: silc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silc
tags:
- Company
- Silicon Photonics
- LiDAR
- Machine Vision
- Sensors
- Semiconductors
- Robotics
- Perimeter Security
- Computer Vision
- Hardware
website: https://silc.com/
---
