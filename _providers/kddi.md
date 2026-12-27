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
  href: https://artifacts.apis.io/kddi/security/kddi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kddi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kddi.com/english/
- group: other
  title: ''
  type: CorporateJapan
  url: https://www.kddi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.apis.kddi.com/
- group: other
  title: ''
  type: OpenDeviceDeveloperSite
  url: https://open-dev.kddi.com/english/overview
- group: docs
  title: ''
  type: CloudPlatformDeveloperGuide
  url: https://doc.cloud-platform.kddi.ne.jp/developer/
- group: other
  title: ''
  type: KDDIGlobal
  url: https://global.kddi.com/
- group: other
  title: ''
  type: KDDIAmerica
  url: https://us.kddi.com/
- group: other
  title: ''
  type: au
  url: https://www.au.com/
- group: other
  title: ''
  type: povo
  url: https://povo.jp/
- group: other
  title: ''
  type: UQMobile
  url: https://www.uqwimax.jp/
- group: company
  title: ''
  type: News
  url: https://news.kddi.com/kddi/corporate/english/newsrelease/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.kddi.com/english/corporate/ir/
- group: other
  title: ''
  type: Sustainability
  url: https://www.kddi.com/english/corporate/csr/
- group: company
  title: ''
  type: Careers
  url: https://www.kddi.com/english/recruit/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/KDDI
- group: other
  title: ''
  type: Aduna
  url: https://adunaglobal.com/
- group: other
  title: ''
  type: CAMARA
  url: https://camaraproject.org/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kddi-corporation
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KDDIofficialchannel
created: '2026-05-25'
description: KDDI Corporation is a Japanese multinational telecommunications operator headquartered in Tokyo, providing mobile, fixed-line, broadband, and enterprise ICT services. KDDI markets its consumer mobile services under the au brand, alongside UQ mobile and povo, and serves enterprise customers globally through KDDI Global and KDDI America. The company operates the KDDI Open API for Developers portal exposing inquiry-gated product APIs including the au PAY Mini App platform, an XR/MEC low-latency application API, a PPM consent management API, and an au mobile Identification Support Service for KYC/identity verification. KDDI also runs the au OPEN DEVICE DEVELOPER SITE for cellular module device certification, and a KDDI Cloud Platform Service knowledge site with developer API references for cloud infrastructure. In 2025 KDDI became an equity partner in Aduna, the GSMA/Ericsson-backed network API venture aggregating CAMARA-aligned carrier APIs (Number Verify, SIM Swap, Quality on
  Demand, Device Location) across global operators. Public OpenAPI specifications are not openly published; API access is provided through contact/inquiry workflows after partner onboarding.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kddi.png
layout: provider
modified: '2026-05-25'
name: KDDI
nav: Providers
network: true
overview: 'KDDI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Mobile Network Operator, Carrier, Japan, and AU.


  KDDI''s developer surface includes product news, GitHub presence, YouTube channel, and 17 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.7
      facet: regulatory
      mean: 20.4
      score: 2.4
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.78
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kddi/kddi-2026-07-25T223539.png
security:
- kind: domain-security
  name: KDDI Domain Security
  slug: kddi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kddi
tags:
- Telecommunications
- Mobile Network Operator
- Carrier
- Japan
- AU
- UQ Mobile
- povo
- Network APIs
- CAMARA
- Aduna
- Identity Verification
- Consent Management
- Mini App
- au PAY
- Extended Reality
- MEC
- Edge Computing
- 5G
- Cloud Platform
- IoT
website: https://www.kddi.com/english/
---
