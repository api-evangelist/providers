---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The MyStericycle.com customer portal provides healthcare organizations with 24/7 online access to account management, waste pickup scheduling, HIPAA and OSHA compliance training, compliance reporting,
  name: MyStericycle Customer Portal
  slug: mystericycle-portal
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/stericycle/plans/stericycle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stericycle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stericycle/rate-limits/stericycle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stericycle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stericycle/finops/stericycle-finops.yml
  title: ''
  type: FinOps
  url: finops/stericycle-finops.yml
- group: auth
  href: https://artifacts.apis.io/stericycle/security/stericycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stericycle-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stericycle
- group: company
  title: ''
  type: Website
  url: https://www.stericycle.com/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.stericycle.com/en-us/customer-portal-guide
- group: start
  title: ''
  type: Portal
  url: https://www.mystericycle.com
- group: other
  title: ''
  type: Solutions
  url: https://www.stericycle.com/en-us/solutions
- group: other
  title: ''
  type: WM Update
  url: https://www.stericycle.com/en-us/wm-update
created: '2026-05-02'
description: Stericycle is a Fortune 500 compliance company specializing in regulated medical waste disposal, sharps management, pharmaceutical waste, secure information destruction, and healthcare compliance training. In November 2024, Stericycle was acquired by Waste Management (WM) for approximately $7.2 billion. The company operates as WM Healthcare Solutions division, serving hospitals, clinics, medical offices, dental practices, veterinary facilities, and other healthcare organizations. Stericycle's MyStericycle customer portal enables online account management, scheduling, compliance training, and billing.
finops:
- has_sources: true
  method: generated
  name: Stericycle Finops
  primary_unit: ''
  service_category: Regulated Waste & Compliance Services
  slug: stericycle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stericycle.png
json_schemas:
- name: Stericycle Compliance Training Record
  property_count: 13
  slug: stericycle-compliance-training
- name: Stericycle Waste Pickup
  property_count: 13
  slug: stericycle-waste-pickup
json_structures:
- name: Stericycle Waste Pickup Structure
  property_count: 0
  slug: stericycle-waste-pickup-structure
jsonld:
- class_count: 22
  name: Stericycle Context
  property_count: 3
  slug: stericycle-context
layout: provider
modified: '2026-05-02'
name: Stericycle
nav: Providers
network: true
overview: 'Stericycle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Waste, Compliance, Waste Management, and Environmental Services.


  The Stericycle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stericycle''s developer surface includes documentation, developer portal, and 8 more developer resources.'
plans:
- name: Stericycle Plans Pricing
  plan_count: 1
  slug: stericycle-plans-pricing
press:
- date: ''
  title: WM Completes Acquisition of Stericycle
  url: https://investors.wm.com/news-releases/news-release-details/wm-completes-acquisition-stericycle
- date: ''
  title: WM Completes Acquisition of Stericycle
  url: https://www.sec.gov/Archives/edgar/data/823768/000110465924113690/tm2427004d3_ex99-1.htm
- date: ''
  title: Stericycle (SRCL) Rose Following an Acquisition ...
  url: https://finance.yahoo.com/news/stericycle-srcl-rose-following-acquisition-074933097.html
- date: ''
  title: Carenet Health Acquires Stericycle Communication Solutions
  url: https://ai-techpark.com/carenet-health-acquires-stericycle-communication-solutions/
- date: ''
  title: Stericycle Opens State-of-the-Art Regulated Medical Waste ...
  url: https://www.prnewswire.com/news-releases/stericycle-opens-state-of-the-art-regulated-medical-waste-incineration-facility-in-nevada-302286800.html
random_paper: 39
rate_limits:
- limit_count: 1
  name: Stericycle Rate Limits
  slug: stericycle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stericycle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stericycle-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stericycle/stericycle-2026-06-20T194548.png
security:
- kind: domain-security
  name: Stericycle Domain Security
  slug: stericycle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stericycle
tags:
- Healthcare
- Medical Waste
- Compliance
- Waste Management
- Environmental Services
- Fortune 500
website: https://www.stericycle.com/en-us
---
