---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/owens-and-minor/security/owens-and-minor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owens-and-minor-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.owens-minor.com/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/owens-minor
- group: company
  title: ''
  type: Website
  url: https://www.owens-minor.com
- group: company
  title: ''
  type: About
  url: https://www.owens-minor.com/about-us/
- group: company
  title: ''
  type: Investors
  url: https://investors.owens-minor.com/
- group: company
  title: ''
  type: Careers
  url: https://www.owens-minor.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.owens-minor.com/contact-us/
- group: agent
  title: ''
  type: LlmsText
  url: https://owens-minor.com/llms.txt
created: '2026-03-21'
description: Owens & Minor is a global Fortune 500 healthcare solutions company providing essential products and services to healthcare providers and manufacturers across the continuum of care, including medical and surgical supplies distribution, home healthcare equipment (Apria, Byram Healthcare), and outsourced logistics. No public APIs or developer portal have been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/owens-and-minor.png
layout: provider
modified: '2026-04-28'
name: Owens & Minor
nav: Providers
network: true
overview: 'Owens & Minor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Healthcare, Medical Supplies, Distribution, and Logistics.


  Owens & Minor''s developer surface includes engineering blog and 8 more developer resources.'
press:
- date: ''
  title: OWENS & MINOR, INC_December 31, 2024
  url: https://www.sec.gov/Archives/edgar/data/75252/000155837025001940/omi-20241231x10k.htm
- date: ''
  title: PLATINUM EQUITY TO ACQUIRE PRODUCTS & ...
  url: https://www.prnewswire.com/news-releases/platinum-equity-to-acquire-products--healthcare-services-business-from-owens--minor-302577545.html
- date: ''
  title: Owens & Minor Announces Major Innovations to Products ...
  url: https://www.businesswire.com/news/home/20250409265381/en/Owens-Minor-Announces-Major-Innovations-to-Products-Healthcare-Services-Network
- date: ''
  title: Owens & Minor rebrands after $375M sale
  url: https://www.beckershospitalreview.com/supply-chain/owens-minor-rebrands-after-375m-sale/
- date: ''
  title: Owens & Minor is in talks to sell Products & Healthcare ...
  url: https://www.massdevice.com/owens-minor-to-sell-products-healthcare-services/
random_paper: 22
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owens-and-minor/owens-and-minor-2026-06-20T191250.png
security:
- kind: domain-security
  name: Owens & Minor Domain Security
  slug: owens-and-minor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: owens-and-minor
tags:
- Fortune 500
- Healthcare
- Medical Supplies
- Distribution
- Logistics
website: https://www.owens-minor.com
---
