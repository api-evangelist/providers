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
- group: docs
  title: ''
  type: Documentation
  url: https://dev.selia.co/
- group: commercial
  href: https://artifacts.apis.io/selia/plans/selia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/selia/llms/selia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selia-llms.txt
- group: other
  href: https://artifacts.apis.io/selia/hosts/selia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/selia-hosts.yml
- group: other
  href: https://artifacts.apis.io/selia/vendors/selia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/selia-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.selia.co/
- group: auth
  href: https://artifacts.apis.io/selia/security/selia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.selia.co
- group: company
  title: ''
  type: Blog
  url: https://www.selia.co/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.selia.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.selia.co/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://selia.kustomer.help/lang/es/
- group: start
  title: ''
  type: SignUp
  url: https://app.selia.co/welcome
- group: start
  title: ''
  type: Login
  url: https://app.selia.co/sign-in/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.selia.co/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seliaco
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.selia.co/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Selia's site, llms.txt and sibling hosts describe a consumer therapy service and apps only; api.selia.co answers just a private health JSON and dev.selia.co is a legacy marketing page, with no API docs, spec or developer program anywhere.
  evidence:
  - status: 200
    url: https://api.selia.co/
  - status: 200
    url: https://dev.selia.co/
  - status: 200
    url: https://www.selia.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Selia is a digital mental health platform, operated by Heal Room Inc. (Delaware) and headquartered in Colombia, that connects Spanish-speaking Latinos across Latin America, the United States and worldwide with certified psychologists, psychiatrists, coaches and nutritionists through online video sessions, a mobile app, free mental-health tests and corporate wellness programs for employers. Selia publishes no public developer program or API; its backend and apps are private.
image: https://cdn.prod.website-files.com/68a623089db639d4919fc029/68ee1417fb32ffc9beb79514_Header%20plantilla%20(20)%20(1).png
layout: provider
modified: '2026-12-23'
name: Selia
nav: Providers
network: true
overview: 'Selia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Telehealth, Healthcare, and Wellness.


  Selia''s developer surface includes documentation, engineering blog, support, signup flow, pricing, and 12 more developer resources.'
plans:
- name: Selia Plans Pricing
  plan_count: 3
  slug: selia-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 23.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.79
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Selia Domain Security
  slug: selia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: selia
tags:
- Company
- Mental Health
- Telehealth
- Healthcare
- Wellness
- Online Therapy
- Latin America
website: https://www.selia.co
---
