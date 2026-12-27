---
access_model:
  confidence: low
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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/airwave/security/airwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airwave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airwave.us/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airwave.us/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://www.airwave.us/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airwave.us/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airwave.us/terms.html
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.nasdaqprivatemarket.com/company/airwave/
- group: commercial
  href: https://artifacts.apis.io/airwave/plans/airwave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airwave-plans-pricing.yml
- group: operate
  title: Security and Incident Notification (Terms of Use §5) — harvest record in regulatory/airwave-regulatory-posture.yml
  type: IncidentNotification
  url: https://www.airwave.us/terms.html
- group: commercial
  href: https://artifacts.apis.io/airwave/terms/airwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airwave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airwave/privacy/airwave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airwave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airwave/eligibility/airwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airwave-eligibility.yml
coverage:
  checked: '2026-09-19'
  detail: The pricing page lists "API integrations — ERP, CRM, CMMS" and "Access to Airwave Glasses SDK" only inside the custom-priced Video Intelligence tier behind a "Talk to us" demo form; the site has no developer, docs or API page (each 302s to /404.html), and the Wavelength backend hosts the public app bundle names (coreapi.wvlnth.net) serve no OpenAPI, docs or discovery document.
  evidence:
  - status: 200
    url: https://www.airwave.us/pricing.html
  - status: 302
    url: https://www.airwave.us/developers
  - status: 302
    url: https://www.airwave.us/docs
  - status: 404
    url: https://coreapi.wvlnth.net/openapi.json
  - status: 404
    url: https://coreapi.wvlnth.net/docs
  reason: sales-gate
  state: gated
created: '2026-09-19'
description: 'Airwave (Indianapolis, founded 2022) is a field intelligence platform for industrial and field-service technicians: ANSI Z87+ smart safety glasses with a built-in camera, microphone and speakers record the job, and the Airwave software turns the footage into inspection reports, job hazard analyses, customer summaries and searchable job notes, with an AI assistant ("Blue") answering questions from uploaded manuals, parts lists and team knowledge. The pricing page lists API integrations (ERP, CRM, CMMS) and an Airwave Glasses SDK only in the custom-priced Video Intelligence tier behind a sales conversation; no public developer documentation, API reference or machine-readable contract is published.'
image: https://www.airwave.us/images/favicon.png
layout: provider
modified: '2026-09-19'
name: Airwave
nav: Providers
network: true
overview: 'Airwave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Field Service Management, Smart Glasses, Wearables, and Computer Vision.


  Airwave''s developer surface includes pricing, support, and 10 more developer resources.'
plans:
- name: Airwave Plans Pricing
  plan_count: 3
  slug: airwave-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 17.9
      score: 10.3
      weight: 0.15
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airwave/airwave-2026-10-11T093440.png
security:
- kind: domain-security
  name: Airwave Domain Security
  slug: airwave-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airwave
tags:
- Company
- Field Service Management
- Smart Glasses
- Wearables
- Computer Vision
- Industrial
- AI Assistant
- Inspection Reports
- Safety
website: https://www.airwave.us/
---
