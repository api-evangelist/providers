---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://theranest.com'', ''status'': 301, ''note'': ''declared website redirects to https://ensorahealth.com/product/theranest-mental-health/ — a different registrable domain (theranest.com -> ensorahealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://ensorahealth.com/news/
- group: auth
  href: https://artifacts.apis.io/theranest/security/theranest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theranest-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ensora-health
- group: company
  title: ''
  type: Website
  url: https://theranest.com
- group: docs
  title: ''
  type: Documentation
  url: https://theranest.zendesk.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/theranest/plans/theranest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theranest-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/theranest/finops/theranest-finops.yml
  title: ''
  type: FinOps
  url: finops/theranest-finops.yml
- group: other
  title: ''
  type: ProductPage
  url: https://ensorahealth.com/product/mental-health/
created: '2026-07-10'
description: TheraNest (now marketed as Ensora Mental Health) is a behavioral and mental health practice management and EHR platform for therapists, counselors, psychologists, and social workers. It covers client intake, scheduling, telehealth, clinical documentation and notes, treatment plans, client portals, insurance billing and claims, and reporting. TheraNest is the flagship mental health product of Ensora Health (formerly Therapy Brands). As of this review, Ensora does not publish a documented, self-serve public developer API for TheraNest - integration is via partnerships, HIPAA-gated interoperability, and contact-sales arrangements rather than an open developer portal. The API entries below are logical resource groupings modeled from the product surface; their endpoints are NOT documented public endpoints (endpointsModeled true).
finops:
- has_sources: true
  method: generated
  name: TheraNest Finops
  primary_unit: ''
  service_category: Healthcare Practice Management and EHR
  slug: theranest-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/theranest.png
layout: provider
modified: '2026-10-06'
name: TheraNest
nav: Providers
network: true
overview: 'TheraNest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Behavioral Health, Mental Health, Electronic Health Records, Practice Management, and Healthcare.


  TheraNest''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: TheraNest Plans Pricing
  plan_count: 5
  slug: theranest-plans-pricing
random_paper: 14
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.88
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theranest/theranest-2026-09-02T163500.png
security:
- kind: domain-security
  name: TheraNest Domain Security
  slug: theranest-domain-security
  summary_line: TLSv1.3 · DMARC
slug: theranest
tags:
- Behavioral Health
- Mental Health
- Electronic Health Records
- Practice Management
- Healthcare
- HIPAA
- Telehealth
- Ensora Health
- Therapy Brands
website: https://theranest.com
---
