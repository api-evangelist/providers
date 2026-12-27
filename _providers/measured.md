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
  href: https://artifacts.apis.io/measured/plans/measured-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/measured-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/measured/llms/measured-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/measured-llms.txt
- group: other
  href: https://artifacts.apis.io/measured/hosts/measured-hosts.yml
  title: ''
  type: Hosts
  url: hosts/measured-hosts.yml
- group: other
  href: https://artifacts.apis.io/measured/vendors/measured-vendors.yml
  title: ''
  type: Vendors
  url: vendors/measured-vendors.yml
- group: auth
  href: https://artifacts.apis.io/measured/security/measured-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/measured-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trymeasured.com/
- group: company
  title: ''
  type: Blog
  url: https://trymeasured.com/blog
- group: operate
  title: ''
  type: Support
  url: https://trymeasured.com/help
- group: start
  title: ''
  type: SignUp
  url: https://quiz.trymeasured.com/?lp=home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trymeasured.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trymeasured.com/privacy
created: '2026-12-09'
description: Measured (Measured Health, operated by Better Health Labs, Inc.) is a Y Combinator-backed US telehealth platform for prescription weight loss. Members take an online quiz, consult with licensed providers from affiliated medical practices, and receive personalized programs combining GLP-1 medications such as semaglutide and tirzepatide (Wegovy, Zepbound) with nutrition counseling and ongoing provider support, plus related wellness medications. Measured does not publish a public developer API, documentation or developer portal on trymeasured.com.
image: https://trymeasured.com/logo.svg
layout: provider
modified: '2026-12-09'
name: Measured
nav: Providers
network: true
overview: 'Measured is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Healthcare, Weight Loss, and GLP-1.


  Measured''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
plans:
- name: Measured Plans Pricing
  plan_count: 5
  slug: measured-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Measured Rate Limits
  slug: measured-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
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
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Measured Domain Security
  slug: measured-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: measured
tags:
- Company
- Telehealth
- Healthcare
- Weight Loss
- GLP-1
- Digital Health
website: https://trymeasured.com/
---
