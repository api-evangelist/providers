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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/phoenix-ca/plans/phoenix-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phoenix-ca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/phoenix-ca/llms/phoenix-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phoenix-ca-llms.txt
- group: other
  href: https://artifacts.apis.io/phoenix-ca/hosts/phoenix-ca-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phoenix-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/phoenix-ca/vendors/phoenix-ca-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phoenix-ca-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.phoenix.ca/
- group: auth
  href: https://artifacts.apis.io/phoenix-ca/security/phoenix-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phoenix-ca-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.phoenix.ca/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.phoenix.ca/faq
- group: company
  title: ''
  type: Blog
  url: https://www.phoenix.ca/knowledge-center
- group: start
  title: ''
  type: Login
  url: https://patient.phoenix.ca/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phoenix.ca/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phoenix.ca/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/phoenix-health-canada
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.phoenix.ca/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.phoenix.ca/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Phoenix Digital Health is a consumer online clinic whose site, llms.txt index of 79 pages and patient portal (a JavaScript app at patient.phoenix.ca) expose no developer docs, API reference or machine-readable contract, and no GitHub org or SDK package was found.
  evidence:
  - status: 200
    url: https://www.phoenix.ca/
  - status: 200
    url: https://www.phoenix.ca/llms.txt
  - status: 200
    url: https://patient.phoenix.ca/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Phoenix (Phoenix Digital Health Inc.) is a Canadian online health clinic for men that connects people in Canada with licensed Canadian healthcare providers for provider-reviewed care in erectile dysfunction, premature ejaculation, hair loss, weight management, skincare, smoking cessation, testosterone and blood testing (Phoenix Labs), with prescriptions delivered by mail and a patient app on iOS and Android. It publishes no public developer API. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/6279483c9fbc834de3c7d7ad/6a5ee180ea36a515fa3f6c52_phoenix-global-og.webp
layout: provider
modified: '2026-12-23'
name: Phoenix
nav: Providers
network: true
overview: 'Phoenix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Pharmacy.


  Phoenix''s developer surface includes pricing, support, engineering blog, and 12 more developer resources.'
plans:
- name: Phoenix Plans Pricing
  plan_count: 3
  slug: phoenix-ca-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phoenix Domain Security
  slug: phoenix-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phoenix-ca
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Pharmacy
- Canada
- Consumer
website: https://www.phoenix.ca/
---
