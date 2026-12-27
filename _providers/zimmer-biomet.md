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
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/zimmer-biomet/security/zimmer-biomet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zimmer-biomet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zimmer-biomet/security/zimmer-biomet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zimmer-biomet-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zimmerbiomet
- group: company
  title: ''
  type: Website
  url: https://www.zimmerbiomet.com
- group: other
  title: ''
  type: Products
  url: https://www.zimmerbiomet.com/en/products-and-solutions/
- group: operate
  title: ''
  type: Support
  url: https://www.zimmerbiomet.com/en/support.html
- group: operate
  title: ''
  type: Contact
  url: https://www.zimmerbiomet.com/en/about-us/contact-us.html
- group: company
  title: Insights in Motion
  type: Blog
  url: https://hub.zimmerbiomet.com
- group: company
  title: ''
  type: Newsroom
  url: https://investor.zimmerbiomet.com/news-and-events
- group: company
  title: ''
  type: Investors
  url: https://investor.zimmerbiomet.com
- group: company
  title: ''
  type: Careers
  url: https://careers.zimmerbiomet.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zimmerbiomet.com/en/corporate/privacy-notice.html
- group: commercial
  title: ''
  type: Legal
  url: https://www.zimmerbiomet.com/en/corporate/legal-notice.html
- group: learn
  title: Zimmer Biomet TV
  type: YouTube
  url: https://zimmerbiomet.tv
created: '2026-03-21'
description: Zimmer Biomet is a global medical technology company that designs, manufactures, and markets orthopedic reconstructive products, sports medicine, biologics, extremities, trauma products, dental implants, and related surgical products. The company is a Fortune 500 organization with operations in over 25 countries and a portfolio of digital and robotic technologies including ZBEdge Dynamic Intelligence, ROSA Robotics, the mymobility patient app, Persona Knee, and ZBEdge Analytics. Zimmer Biomet does not currently publish a public REST API developer portal; its digital platforms are surfaced through partner integrations, hospital systems, and proprietary devices.
features:
- description: Integrated digital and robotic technologies leveraging data, analytics, and AI.
  name: ZBEdge Dynamic Intelligence
- description: Surgical robotic systems for knee, hip, and shoulder procedures.
  name: ROSA Robotics
- description: Patient-facing digital care management application.
  name: mymobility
- description: Data analytics platform for surgical outcomes and clinical insights.
  name: ZBEdge Analytics
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zimmer-biomet.png
layout: provider
modified: '2026-05-03'
name: Zimmer Biomet
nav: Providers
network: true
overview: 'Zimmer Biomet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Orthopedics, Healthcare, Robotics, and Fortune 500.


  Zimmer Biomet''s developer surface includes support, engineering blog, legal docs, YouTube channel, and 10 more developer resources.'
press:
- date: ''
  title: Zimmer Biomet Announces Second Quarter 2025 Financial ...
  url: https://investor.zimmerbiomet.com/news-and-events/news/2025/08-07-2025-113110277
- date: ''
  title: Zimmer Biomet and Hospital for Special Surgery (HSS ...
  url: https://investor.zimmerbiomet.com/news-and-events/news/2022/07-28-2022-120241000
- date: ''
  title: RevelAi Health and Zimmer Biomet Announce Exclusive ...
  url: https://investor.zimmerbiomet.com/news-and-events/news/2024/06-12-2024
- date: ''
  title: Zimmer Biomet to Release New Data, Highlight Key ...
  url: https://www.prnewswire.com/news-releases/zimmer-biomet-to-release-new-data-highlight-key-innovations-at-american-academy-of-orthopaedic-surgeons-annual-meeting-302696434.html
- date: ''
  title: Zimmer Biomet Debuts First-of-its-Kind Artificial Intelligence ...
  url: https://orthofeed.com/2022/05/10/zimmer-biomet-debuts-first-of-its-kind-artificial-intelligence-capabilities-for-omni-suite-intelligent-operating-room/
random_paper: 25
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zimmer-biomet/zimmer-biomet-2026-06-20T201909.png
security:
- kind: domain-security
  name: Zimmer Biomet Domain Security
  slug: zimmer-biomet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zimmer Biomet Vulnerability Disclosure
  slug: zimmer-biomet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zimmer-biomet
tags:
- Medical Devices
- Orthopedics
- Healthcare
- Robotics
- Fortune 500
use_cases:
- description: Orthopedic reconstruction for knee, hip, shoulder, and other joints.
  name: Joint Reconstruction
- description: Products and solutions for sports-related injuries and procedures.
  name: Sports Medicine
- description: Trauma fixation systems for fractures and orthopedic emergencies.
  name: Trauma
- description: Dental implant systems and prosthetic components.
  name: Dental Implants
- description: Robotic-assisted surgery for orthopedic procedures.
  name: Surgical Robotics
website: https://www.zimmerbiomet.com
---
