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
- group: company
  title: ''
  type: Website
  url: https://carlsmed.com/
- group: company
  title: ''
  type: Blog
  url: https://carlsmed.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://carlsmed.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carlsmed.com/privacy-policy/
- group: commercial
  title: ''
  type: ConsumerHealthDataPrivacy
  url: https://carlsmed.com/consumer-health-data-privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://carlsmed.com/carlsmed-careers/
- group: other
  title: ''
  type: Patents
  url: https://carlsmed.com/patents/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.carlsmed.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/carlsmed_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carlsmed
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/id1645347993
- group: agent
  href: https://artifacts.apis.io/carlsmed/llms/carlsmed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carlsmed-llms.txt
- group: auth
  href: https://artifacts.apis.io/carlsmed/security/carlsmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carlsmed-domain-security.yml
- group: other
  href: https://artifacts.apis.io/carlsmed/privacy/carlsmed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carlsmed-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Carlsmed ships real clinical software — the aprevo AI planning platform and the myaprevo surgeon app — but only as an end-user product distributed through the Apple App Store and a sales representative; carlsmed.com has no api./developer./docs./app. hostname in DNS, and the only machine-readable JSON on the host is the marketing site's stock WordPress core REST API at /wp-json/.
  evidence:
  - status: 404
    url: https://carlsmed.com/openapi.json
  - status: 404
    url: https://carlsmed.com/.well-known/agent-card.json
  - status: 404
    url: https://carlsmed.com/.well-known/security.txt
  - status: 404
    url: https://carlsmed.com/llms.txt
  - status: 404
    url: https://carlsmed.com/graphql
  - status: 200
    url: https://carlsmed.com/wp-json/
  - status: 200
    url: https://carlsmed.com/myaprevo/
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: 'Carlsmed (Nasdaq: CARL) is a Carlsbad, California medical technology company that builds personalized spine surgery. Its aprevo technology platform combines AI-enabled segmentation of a patient''s own imaging with prior-outcomes data to produce a personalized surgical plan and patient-specific interbody fusion devices, manufactured on a digital production line and delivered to hospitals in under ten days. The platform is FDA-cleared for lumbar and cervical indications, holds FDA Breakthrough Device Designation, and earned CMS New Technology Add-On Payment status for cervical fusion in 2025. Surgeons review, approve and track plans through the myaprevo iOS application. Carlsmed operates under ISO 13485 and MDSAP certification and completed its IPO in July 2025. It publishes no public developer program, API documentation, or machine-readable API contract.'
image: https://carlsmed.com/wp-content/uploads/2024/10/Frame-3-1.png
layout: provider
modified: '2026-08-09'
name: Carlsmed
nav: Providers
network: true
overview: 'Carlsmed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Surgery, and Spine.


  Carlsmed''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.5
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carlsmed/carlsmed-2026-09-02T145017.png
security:
- kind: domain-security
  name: Carlsmed Domain Security
  slug: carlsmed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carlsmed
tags:
- Company
- Healthcare
- Medical Devices
- Surgery
- Spine
- Artificial Intelligence
- Personalized Medicine
- Medical Imaging
- Implants
- Digital Manufacturing
website: https://carlsmed.com/
---
