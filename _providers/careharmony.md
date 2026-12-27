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
- group: other
  href: https://artifacts.apis.io/careharmony/vendors/careharmony-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careharmony-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/careharmony/plans/careharmony-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/careharmony-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/careharmony/hosts/careharmony-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careharmony-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://care-harmony.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://care-harmony.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://care-harmony.com/pricing-simple/
- group: start
  title: ''
  type: Login
  url: https://patient.care-harmony.com/login
- group: company
  title: ''
  type: Blog
  url: https://care-harmony.com/blog/
- group: auth
  href: https://artifacts.apis.io/careharmony/security/careharmony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careharmony-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://care-harmony.com
- group: commercial
  href: https://artifacts.apis.io/careharmony/terms/careharmony-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careharmony-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careharmony/privacy/careharmony-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careharmony-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: The company website redirects to an unrelated e‑commerce site and provides no developer documentation or API.
  evidence:
  - status: 200
    url: https://careharmony.com
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: CareHarmony is a chronic care management company delivering coordinated, personalized health services. Their mission is to make personalized, coordinated care possible for every patient through fee‑for‑service programs, remote patient monitoring, and value‑based care solutions. They offer chronic care management, preventive care programs, annual wellness visits, transitional care management, and address social determinants of health.
layout: provider
modified: '2026-10-07'
name: Careharmony
nav: Providers
network: true
overview: 'Careharmony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Chronic Care, Remote Monitoring, and Value-Based.


  Careharmony''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Careharmony Plans Pricing
  plan_count: 3
  slug: careharmony-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 18.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/careharmony/careharmony-2026-11-03T123328.png
security:
- kind: domain-security
  name: Careharmony Domain Security
  slug: careharmony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: careharmony
tags:
- Company
- Healthcare
- Chronic Care
- Remote Monitoring
- Value-Based
- Software-as-a-Service
website: https://care-harmony.com
---
