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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/healthspark/plans/healthspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/healthspark-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/healthspark/llms/healthspark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthspark-llms.txt
- group: other
  href: https://artifacts.apis.io/healthspark/hosts/healthspark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthspark-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthspark/vendors/healthspark-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthspark-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://joinhealthspark.com/product/plans-of-care
- group: auth
  href: https://artifacts.apis.io/healthspark/security/healthspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthspark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinhealthspark.com/
- group: company
  title: ''
  type: Blog
  url: https://joinhealthspark.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://joinhealthspark.com/contact
- group: start
  title: ''
  type: Login
  url: https://provider.joinhealthspark.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinhealthspark.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinhealthspark.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/health-spark/
- group: other
  title: ''
  type: X
  url: https://x.com/joinhealthspark
created: '2026-12-16'
description: HealthSpark is a San Francisco company (Y Combinator, Fall 2024 batch) that helps physical therapists start and run their own independent practices. Its all-in-one platform gets PTs credentialed with insurers, bills visits in-network or out-of-network, checks eligibility, and handles practice admin, with an EHR covering scheduling, patient management, plans of care, an AI scribe, telehealth, faxing, a patient portal and an iPhone app, plus payouts twice a month. No public developer API is advertised on its site.
image: https://joinhealthspark.com/images/logo-lowercase.png
layout: provider
modified: '2026-12-16'
name: HealthSpark
nav: Providers
network: true
overview: 'HealthSpark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Physical Therapy, Electronic Health Records, and Medical Billing.


  HealthSpark''s developer surface includes pricing, engineering blog, signup flow, and 11 more developer resources.'
plans:
- name: HealthSpark Plans Pricing
  plan_count: 1
  slug: healthspark-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: HealthSpark Rate Limits
  slug: healthspark-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HealthSpark Domain Security
  slug: healthspark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healthspark
tags:
- Company
- Healthcare
- Physical Therapy
- Electronic Health Records
- Medical Billing
- Credentialing
- Practice Management
- Telehealth
website: https://joinhealthspark.com/
---
