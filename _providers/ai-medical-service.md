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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://en.ai-ms.com/en/news
- group: auth
  href: https://artifacts.apis.io/ai-medical-service/security/ai-medical-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-medical-service-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.ai-ms.com/
- group: company
  title: ''
  type: About
  url: https://en.ai-ms.com/about
- group: other
  title: ''
  type: Company
  url: https://en.ai-ms.com/company
- group: company
  title: ''
  type: News
  url: https://en.ai-ms.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.ai-ms.com/privacy
- group: auth
  title: ''
  type: InformationSecurityPolicy
  url: https://en.ai-ms.com/security
- group: other
  href: https://artifacts.apis.io/ai-medical-service/privacy/ai-medical-service-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-medical-service-privacy-policy.yml
created: '2026-07-17'
description: AI Medical Service Inc. (AIM) is a Tokyo-based med-tech company founded in September 2017 with the mission to save lives worldwide by eliminating gastrointestinal cancers through earlier detection. AIM develops endoscopic AI (artificial intelligence) that assists physicians in real-time diagnostic imaging of the digestive tract, drawing on joint research with more than 100 medical institutions. Its flagship gastroAI family of endoscopic image diagnosis support software has secured regulatory approval in Japan, Singapore, and Thailand, and an earlier FDA approval in the United States. The company distributes its AI on-premise today and is building an in-house cloud platform to broaden access; it currently publishes no public developer API, OpenAPI specification, or developer portal. This API Evangelist profile tracks the company as a health-tech lead backed by SoftBank Vision Fund.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ai-medical-service.png
layout: provider
modified: '2026-10-06'
name: AI Medical Service
nav: Providers
network: true
overview: 'AI Medical Service is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Artificial Intelligence, Medical Imaging, and Endoscopy.


  AI Medical Service''s developer surface includes engineering blog, product news, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 6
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.7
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
screenshot: https://apis.io/screenshots/ai-medical-service/ai-medical-service-2026-07-25T195338.png
security:
- kind: domain-security
  name: AI Medical Service Domain Security
  slug: ai-medical-service-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ai-medical-service
tags:
- Company
- Health Tech
- Artificial Intelligence
- Medical Imaging
- Endoscopy
- Diagnostics
- Gastroenterology
- Oncology
- Japan
website: https://en.ai-ms.com/
---
