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
api_count: 3
apis:
- description: 'Modeled product-area API for client/patient records - the people a practice serves, their demographics, contact details, and intake information. endpointsModeled: true. Carepatron does not publish a d'
  name: Carepatron Clients API (Modeled)
  provenance: unpublished
  slug: carepatron-clients-api
- description: 'Modeled product-area API for clinical notes, forms, intakes, templates, and AI-assisted documentation (the AI scribe / note taker). endpointsModeled: true. Carepatron does not publish a developer API '
  name: Carepatron Notes and Documentation API (Modeled)
  provenance: unpublished
  slug: carepatron-notes-api
- description: 'Modeled product-area API for billing - invoices, payments, and insurance claim management. endpointsModeled: true. Carepatron does not publish a developer API for this surface; there is no documented '
  name: Carepatron Billing API (Modeled)
  provenance: unpublished
  slug: carepatron-billing-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.carepatron.com/blog/
- group: auth
  href: https://artifacts.apis.io/carepatron/security/carepatron-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/carepatron-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/carepatron/security/carepatron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carepatron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carepatron.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carepatron
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Carepatron
- group: docs
  title: ''
  type: Documentation
  url: https://help.carepatron.com/en/
- group: commercial
  href: https://artifacts.apis.io/carepatron/plans/carepatron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carepatron-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.carepatron.com/pricing/
created: '2026-07-10'
description: Carepatron is a cloud-based healthcare practice management and EHR platform for therapists, counselors, psychologists, health coaches, nutritionists, and other practitioners. It brings client records, appointment scheduling and online booking, telehealth, AI-assisted clinical notes and documentation, and billing/invoicing with insurance claims into one workspace, and markets HIPAA/SOC/GDPR compliance across 100,000+ clinicians in 120+ countries. As of this review Carepatron does NOT publish a documented public developer API - its pricing page lists "API (coming soon)" on the Advanced plan, and there is no developer portal, API reference, published base URL, OpenAPI definition, or SDK. Third-party connectivity today is limited to a handful of native integrations (Zoom, accounting software, Google Tag Manager). The APIs listed below are logical/product-area groupings modeled from Carepatron's own feature set; their endpoints are NOT documented and are marked as modeled, not confirmed.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carepatron.png
layout: provider
modified: '2026-10-06'
name: Carepatron
nav: Providers
network: true
overview: 'Carepatron publishes no API. The 3 entries listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Healthcare, Practice Management, Electronic Health Records, Therapy, and Telehealth.


  Carepatron''s developer surface includes engineering blog, documentation, pricing, and 6 more developer resources.'
plans:
- name: Carepatron Plans Pricing
  plan_count: 3
  slug: carepatron-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carepatron/carepatron-2026-07-25T204552.png
security:
- kind: domain-security
  name: Carepatron Domain Security
  slug: carepatron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Carepatron Trust Center
  slug: carepatron-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
slug: carepatron
tags:
- Healthcare
- Practice Management
- Electronic Health Records
- Therapy
- Telehealth
- Scheduling
- Clinical Notes
- Medical Billing
website: https://www.carepatron.com
---
