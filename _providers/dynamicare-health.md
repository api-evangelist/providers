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
api_count: 1
apis:
- description: DynamiCare Health provides a digital therapeutics platform; API details are not publicly documented.
  name: DynamiCare Health API
  slug: dynamicare-health-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dynamicare-health/plans/dynamicare-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dynamicare-health-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dynamicare-health/hosts/dynamicare-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dynamicare-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/dynamicare-health/vendors/dynamicare-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dynamicare-health-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dynamicarehealth.com/pricing
- group: auth
  href: https://artifacts.apis.io/dynamicare-health/security/dynamicare-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynamicare-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dynamicarehealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dynamicarehealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dynamicarehealth.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.dynamicarehealth.com/news
- group: commercial
  href: https://artifacts.apis.io/dynamicare-health/terms/dynamicare-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dynamicare-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dynamicare-health/privacy/dynamicare-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dynamicare-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dynamicare-health/eligibility/dynamicare-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dynamicare-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dynamicare-health/data-license/dynamicare-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dynamicare-health-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: Pricing page provides only HTML documentation with no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.dynamicarehealth.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: DynamiCare Health provides technology solutions for substance use recovery, offering digital therapeutics, contingency management, and support tools for individuals, families, and health plans. Their platform integrates evidence‑based interventions, insurance navigation, and outcome tracking to improve recovery outcomes.
image: http://static1.squarespace.com/static/5bfc6a4db98a78e1c648c1bd/t/62ea0b966e6ec602d25c874d/1761931210827/Dynamicare-OpenGraph-Image.jpg?format=1500w
layout: provider
modified: '2026-10-24'
name: DynamiCare Health
nav: Providers
network: true
overview: 'DynamiCare Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Digital Therapeutics, Substance Use Recovery, Health Tech, and Mental Health.


  DynamiCare Health''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: DynamiCare Health Plans Pricing
  plan_count: 5
  slug: dynamicare-health-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dynamicare-health/dynamicare-health-2026-11-03T131140.png
security:
- kind: domain-security
  name: DynamiCare Health Domain Security
  slug: dynamicare-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dynamicare-health
tags:
- Health
- Digital Therapeutics
- Substance Use Recovery
- Health Tech
- Mental Health
website: https://www.dynamicarehealth.com/
---
