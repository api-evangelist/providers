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
  href: https://artifacts.apis.io/icardioai/security/icardioai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icardioai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icardio.ai/
- group: start
  title: ''
  type: SignUp
  url: https://icardio.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.icardio.ai/login
- group: operate
  title: ''
  type: Support
  url: https://icardio.ai/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/19196888
created: '2026-07-17'
description: Icardio.AI (iCardio.ai) builds artificial-intelligence software that automates the interpretation of cardiac ultrasound (echocardiography). Its FDA 510(k)-cleared products include EchoMeasure, which identifies cardiac phases and automatically measures anatomical structures to produce comprehensive echo reports, and CardioVision, which automatically detects aortic stenosis and structural heart disease from ultrasound clips (also granted FDA Breakthrough Device Designation). Additional tooling includes EchoCheck image-quality and view classification, quantitative linear and volumetric measurements, qualitative structural-disease analysis, and EchoGPT image-to-text description. The company trains on a database of 200M+ echocardiography images and partners with ultrasound manufacturers, PACS vendors, and healthcare systems, offering API integration into enterprise PACS workflows. Icardio.AI is a Techstars portfolio company.
image: https://cdn.prod.website-files.com/606619d2b787374f8f805ff3/608b27d902206cc31d3f4442_icardio-logo.svg
layout: provider
modified: '2026-07-19'
name: Icardio.AI
nav: Providers
network: true
overview: 'Icardio.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Machine Learning, and Cardiology.


  Icardio.AI''s developer surface includes signup flow, support, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icardioai/icardioai-2026-07-25T222002.png
security:
- kind: domain-security
  name: Icardio.AI Domain Security
  slug: icardioai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icardioai
tags:
- Company
- Healthcare
- Artificial Intelligence
- Machine Learning
- Cardiology
- Echocardiography
- Medical Imaging
- Ultrasound
- FDA Cleared
- Clinical Decision Support
website: https://icardio.ai/
---
