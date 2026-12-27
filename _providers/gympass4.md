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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for retrieving payroll deduction files as documented.
  name: Wellhub Payroll API
  slug: wellhub-payroll-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/gympass4/plans/gympass4-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gympass4-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gympass4/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.wellhub.com/
- group: agent
  href: https://artifacts.apis.io/gympass4/llms/gympass4-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gympass4-llms.txt
- group: agent
  href: https://artifacts.apis.io/gympass4/well-known/gympass4-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gympass4-well-known.yml
- group: other
  href: https://artifacts.apis.io/gympass4/hosts/gympass4-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gympass4-hosts.yml
- group: other
  href: https://artifacts.apis.io/gympass4/vendors/gympass4-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gympass4-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellhub.com/en-us/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellhub.com/en-us/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://wellhub.com/en-us/plans-pricing
- group: company
  title: ''
  type: Newsroom
  url: https://wellhub.com/en-us/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://wellhub.com/en-us/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://wellhub.com/en-us/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-hub.wellhub.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.wellhub.com/
- group: auth
  href: https://artifacts.apis.io/gympass4/security/gympass4-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gympass4-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gympass4/security/gympass4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gympass4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellhub.com
coverage:
  checked: '2026-12-03'
  detail: OpenAPI spec at https://api.wellhub.com/openapi.json returns 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.wellhub.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-02'
description: Gympass is a global corporate wellness platform that provides employees with access to a wide network of gyms, fitness classes, and wellbeing services. Companies can offer flexible membership options, track usage, and integrate the service into their HR benefits. The platform supports multiple languages, offers analytics for employers, and partners with fitness providers worldwide to promote healthier workforces.
image: https://assets-cdn.wellhub.com/images/mep-cms/EN_UK_IT_meta_d8c2bf8ba9.png
layout: provider
modified: '2026-12-02'
name: Gympass
nav: Providers
network: true
overview: 'Gympass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Corporate Benefits, Fitness, and Human Resources.


  Gympass'' developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Gympass Plans Pricing
  plan_count: 21
  slug: gympass4-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 20.2
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gympass4/gympass4-2026-12-08T213646.png
security:
- kind: domain-security
  name: Gympass Domain Security
  slug: gympass4-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gympass Trust Center
  slug: gympass4-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: gympass4
tags:
- Company
- Wellness
- Corporate Benefits
- Fitness
- Human Resources
website: https://wellhub.com
---
