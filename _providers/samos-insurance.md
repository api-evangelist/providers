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
  href: https://artifacts.apis.io/samos-insurance/plans/samos-insurance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samos-insurance-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/samos-insurance/llms/samos-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samos-insurance-llms.txt
- group: other
  href: https://artifacts.apis.io/samos-insurance/hosts/samos-insurance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/samos-insurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/samos-insurance/vendors/samos-insurance-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/samos-insurance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/samos-insurance/security/samos-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samos-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.samos.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.samos.com/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.samos.com/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.samos.com/en/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.samos.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.samos.com/en/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/samosinsure/
- group: other
  title: ''
  type: X
  url: https://x.com/samosinsure
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SamosInsurance
created: '2026-12-23'
description: 'Samos (Samos Insurance) is a Kitchener, Ontario-based insurtech and Y Combinator W2022 graduate that sells simple, affordable insurance online for medical-procedure risk in Canada: Surgical Risk Insurance covering accidental death during a scheduled surgery, and Birth Coverage Insurance for expectant parents. Customers get an instant quote, digital verification with no medical exams, and sign and pay online; key-person coverage is offered to businesses.'
image: https://samos.com/logo/favicon.png
layout: provider
modified: '2026-12-23'
name: Samos Insurance
nav: Providers
network: true
overview: 'Samos Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Life Insurance, and Surgical Risk Insurance.


  Samos Insurance''s developer surface includes pricing, engineering blog, support, YouTube channel, and 10 more developer resources.'
plans:
- name: Samos Insurance Plans Pricing
  plan_count: 3
  slug: samos-insurance-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Samos Insurance Domain Security
  slug: samos-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: samos-insurance
tags:
- Company
- Insurance
- Insurtech
- Life Insurance
- Surgical Risk Insurance
- Health
- Canada
- Y Combinator
website: https://www.samos.com
---
