---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 4
apis:
- description: Partner-gated developer capability, modeled from PocketHealth's public developer-program description. Lets a RIS/PACS/VNA vendor enroll patients for PocketHealth access natively from within the vendor
  name: PocketHealth Patient Enrollment API
  provenance: modeled
  slug: pockethealth-patient-enrollment-api
- description: Partner-gated developer capability, modeled from PocketHealth's public developer-program description. Captures and manages electronic patient consent for sharing diagnostic imaging and reports, so tha
  name: PocketHealth Electronic Consent API
  provenance: modeled
  slug: pockethealth-consent-api
- description: Partner-gated developer capability, modeled from PocketHealth's public developer-program description. Automates secure background delivery of DICOM imaging studies and associated reports from any DICO
  name: PocketHealth Record Delivery API
  provenance: modeled
  slug: pockethealth-record-delivery-api
- description: 'Partner-gated capability, modeled from PocketHealth''s public Image Exchange product description. Supports provider-to-provider imaging exchange across external hospitals and out-of-province networks, '
  name: PocketHealth Image Exchange API
  provenance: modeled
  slug: pockethealth-image-exchange-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.pockethealth.com/news-category/patients/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pockethealth.com/feed/
- group: auth
  href: https://artifacts.apis.io/pockethealth/security/pockethealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pockethealth-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pockethealth
- group: company
  title: ''
  type: Website
  url: https://www.pockethealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.pockethealth.com/developers/
- group: commercial
  href: https://artifacts.apis.io/pockethealth/plans/pockethealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pockethealth-plans-pricing.yml
created: '2026-07-05'
description: PocketHealth is a patient-centric medical imaging platform that lets patients access, view, store, and share their diagnostic imaging (DICOM) and reports online, and lets healthcare providers exchange imaging across institutions and networks. PocketHealth also publishes an open, RESTful developer API aimed at RIS/PACS/VNA vendors, letting them embed PocketHealth's patient enrollment, electronic consent, and background record-delivery workflows natively into their own clinical software. The developer API is partner-gated - it is free forever for RIS/PACS vendors, healthcare providers, and physicians, but the full technical reference (base URL, endpoint paths, authentication) is not published on the open web; engaged vendors are assigned a dedicated integration rep who provides testing resources and detailed documentation. As a result the APIs below are modeled from PocketHealth's public developer-program descriptions rather than a public API reference or OpenAPI definition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pockethealth.png
layout: provider
modified: '2026-10-06'
name: PocketHealth
nav: Providers
network: true
overview: 'PocketHealth is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging, Healthcare, DICOM, Image Exchange, and RIS.


  PocketHealth''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
plans:
- name: PocketHealth Plans Pricing
  plan_count: 5
  slug: pockethealth-plans-pricing
random_paper: 36
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 10.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.15
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 9.1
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
screenshot: https://apis.io/screenshots/pockethealth/pockethealth-2026-09-02T151602.png
security:
- kind: domain-security
  name: PocketHealth Domain Security
  slug: pockethealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pockethealth
tags:
- Medical Imaging
- Healthcare
- DICOM
- Image Exchange
- RIS
- PACS
- Interoperability
- Patient Access
- Health IT
website: https://www.pockethealth.com
---
