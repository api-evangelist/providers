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
- group: auth
  href: https://artifacts.apis.io/romtech/security/romtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/romtech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://romtech.com/
- group: company
  title: ''
  type: About
  url: https://romtech.com/about-romtech/
- group: other
  title: ''
  type: Product
  url: https://romtech.com/portableconnect/
- group: company
  title: ''
  type: Blog
  url: https://romtech.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://romtech.com/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://romtech.com/press-releases/
- group: other
  title: ''
  type: MediaRoom
  url: https://romtech.com/romtech-media-room/
- group: operate
  title: ''
  type: Support
  url: https://romtech.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://romtech.com/frequently-asked-questions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://romtech.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://romtech.com/terms/
- group: other
  title: ''
  type: Patents
  url: https://romtech.com/patents/
- group: company
  title: ''
  type: Careers
  url: https://www.paycomonline.net/v4/ats/web.php/portal/74B8425BF3D1B3ACB19CC1353DC5FA0E/career-page
- group: start
  title: ''
  type: ClinicianPortal
  url: https://portal.romtech.com/
- group: other
  title: ''
  type: GovernmentPurchasing
  url: https://romtech.com/veterans-affairs-purchasing/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/romtech-stock
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/romtechnologies
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ROMTechnologies
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC0WlP8_td5Liz0Wq-TvdZ5Q
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/romtech_rehab/
- group: agent
  href: https://artifacts.apis.io/romtech/llms/romtech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/romtech-llms.txt
- group: commercial
  href: https://artifacts.apis.io/romtech/terms/romtech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/romtech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/romtech/privacy/romtech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/romtech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/romtech/eligibility/romtech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/romtech-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/romtech/data-license/romtech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/romtech-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: ROMTech ships real connected software — the PortableConnect device app, the AccuAngle wearable and a React Clinician Portal at portal.romtech.com — but only as a prescription end-user product, and the portal's own JavaScript bundle names its backend as a private, undocumented API at https://middleware.romtech.com/api/ that answers HTTP 500 on every discovery path (/swagger/v1/swagger.json, /openapi.json, /.well-known/*) while returning {"success":true,"data":"az-middleware"} on /api, so there is no published contract, SDK, or developer portal to catalog.
  evidence:
  - status: 404
    url: https://romtech.com/openapi.json
  - status: 404
    url: https://romtech.com/.well-known/agent-card.json
  - status: 404
    url: https://romtech.com/graphql
  - status: 200
    url: https://romtech.com/llms.txt
  - status: 200
    url: https://romtech.com/wp-json/
  - status: 200
    url: https://portal.romtech.com/openapi.json
  - status: 200
    url: https://middleware.romtech.com/api/
  - status: 500
    url: https://middleware.romtech.com/swagger/v1/swagger.json
  - status: 200
    url: https://connect.romtech.com/
  - status: 404
    url: https://api.github.com/orgs/romtech
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'ROMTech (ROM Technologies, Inc.) is a privately held medical technology company headquartered in Brookfield, Connecticut that builds connected orthopedic rehabilitation technology. Its flagship product, the PortableConnect Adaptive Telemed Technology, is a prescription, clinician-delivered home rehabilitation device for patients recovering from total knee replacement, total hip replacement, joint manipulation and ACL repair. Adaptive pedal technology adjusts automatically to a patient''s current range of motion across four therapy modes (passive, active-assisted, active and resistance); the AccuAngle Bluetooth wearable measures knee flexion and extension during each session; and the PortableConnect App runs a prescribed protocol of three to five daily sessions over a typical four-to-eight-week plan. Session data — range of motion, adherence and key health metrics — streams to a Clinician Portal where the prescribing surgeon reviews real-time reports and adjusts the protocol
  remotely, with in-app telemedicine for face-to-face follow-ups. The technology began as the ROM3 Rehab device. ROMTech was named to Fast Company''s Most Innovative Companies list for 2025 and to the LexisNexis Top 100 Global Innovators for 2026, and sells to clinicians, health systems and the Department of Veterans Affairs. ROMTech runs no public developer program: it publishes no OpenAPI, SDK, webhook catalog or developer documentation, and the Clinician Portal at portal.romtech.com is a closed single-page application backed by a private, undocumented API at middleware.romtech.com/api.'
image: https://romtech.com/wp-content/themes/romtech2021/img/logo.png
layout: provider
modified: '2026-08-26'
name: ROMTech
nav: Providers
network: true
overview: 'ROMTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Rehabilitation, and Physical Therapy.


  ROMTech''s developer surface includes engineering blog, support, FAQ, YouTube channel, and 22 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 11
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/romtech/romtech-2026-09-02T154109.png
security:
- kind: domain-security
  name: ROMTech Domain Security
  slug: romtech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: romtech
tags:
- Company
- Healthcare
- Medical Devices
- Rehabilitation
- Physical Therapy
- Telehealth
- Remote Patient Monitoring
- Orthopedics
- Digital Health
- Connected Devices
- Wearables
website: https://romtech.com/
---
