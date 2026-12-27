---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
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
api_count: 5
apis:
- description: Modeled surface for submitting dental radiographs (bitewing, periapical, panoramic, CBCT) to Overjet's FDA-cleared Vision AI for analysis. In production this is fed by connector software and DICOM ima
  name: Overjet Vision AI Image Analysis API
  provenance: modeled
  slug: overjet-image-analysis-api
- description: Modeled surface for retrieving structured AI findings for an analyzed radiograph - detected and outlined caries, calculus, bone level and bone-loss measurements, periapical radiolucencies (PARLs), and
  name: Overjet Detections & Findings API
  provenance: modeled
  slug: overjet-detections-api
- description: Modeled surface for Overjet's automated dental insurance verification - checking patient eligibility and benefits and returning coverage details for a practice. Delivered as a product feature and paye
  name: Overjet Insurance Verification API
  provenance: modeled
  slug: overjet-insurance-verification-api
- description: Modeled payer-side surface for AI-assisted dental claim review - Overjet's ReviewPASS applies Vision AI to attached radiographs to support automated approvals and reduce manual review and downcoding d
  name: Overjet Claims Review (ReviewPASS) API
  provenance: modeled
  slug: overjet-claims-review-api
- description: Modeled surface for Overjet's DSO analytics - clinical and operational insights aggregated across practices and providers (diagnostic consistency, treatment acceptance, and utilization). Provided as a
  name: Overjet DSO Analytics API
  provenance: modeled
  slug: overjet-analytics-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/overjet/security/overjet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overjet-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/overjet
- group: company
  title: ''
  type: Website
  url: https://www.overjet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.overjet.com/resources
- group: other
  title: ''
  type: SignIn
  url: https://clinic.overjet.ai/signin
- group: start
  title: ''
  type: Demo
  url: https://info.overjet.com/hp-book-your-demo
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.overjet.com/legal/trust-center
- group: company
  title: ''
  type: Blog
  url: https://www.overjet.com/blog
- group: other
  href: https://artifacts.apis.io/overjet/compliance/overjet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/overjet-compliance.yml
created: '2026-07-05'
description: Overjet is a dental AI platform that applies FDA-cleared computer vision to dental radiographs (bitewings, periapicals, panoramics, and CBCT) to detect, outline, and quantify oral health conditions - caries, calculus, bone level and bone loss, periapical radiolucencies (PARLs), and anatomical structures - for dental providers, DSOs, and insurance payers. Overjet is not a self-serve public API. Its AI is delivered as OEM/partner integrations embedded into imaging systems and practice management software (Open Dental, Dentrix, Dentrix Ascend/Enterprise, Eaglesoft, Oryx, CareStack, and others) via connector software and DICOM image routing, plus payer-side products for insurance verification and claim review (ReviewPASS). Any programmatic access is arranged privately under a partner or enterprise agreement; there is no public developer portal or published API reference as of this catalog entry. The APIs listed below are logical, honestly-modeled surfaces (endpointsModeled) representing
  the capabilities Overjet exposes to integration partners, not documented public endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/overjet.png
layout: provider
modified: '2026-07-05'
name: Overjet
nav: Providers
network: true
overview: 'Overjet is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Dental AI, Healthcare, Radiograph Analysis, and Computer Vision.


  Overjet''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 12.1
      score: 6.1
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/overjet/overjet-2026-08-07T191136.png
security:
- kind: domain-security
  name: Overjet Domain Security
  slug: overjet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: overjet
tags:
- Dental
- Dental AI
- Healthcare
- Radiograph Analysis
- Computer Vision
- Medical Imaging
- Caries Detection
- Insurance
- Partner API
- Gated
website: https://www.overjet.com/
---
