---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wagetap.com/
- group: commercial
  href: https://artifacts.apis.io/wagetap/plans/wagetap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wagetap-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wagetap/hosts/wagetap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wagetap-hosts.yml
- group: other
  href: https://artifacts.apis.io/wagetap/vendors/wagetap-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wagetap-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wagetap/security/wagetap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wagetap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wagetap.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wagetap.com/blog/
- group: operate
  title: ''
  type: FAQ
  url: https://www.wagetap.com/faq/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wagetap.com/faq/
- group: start
  title: ''
  type: SignUp
  url: https://au.signup.wagetap.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wagetap.com/terms/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wagetap.com/terms/latest/
- group: operate
  title: ''
  type: Support
  url: https://www.wagetap.com/terms/complaints/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.wagetap.com/terms/privacy/
coverage:
  checked: '2026-12-24'
  detail: Wagetap is an Australian consumer wage-advance app whose site (www.wagetap.com, sitemap and FAQ) offers only app downloads and a consumer sign-up; dev.wagetap.com is a copy of the marketing site, not a developer portal, and no OpenAPI, GraphQL, MCP, SDK or llms.txt was found on any of its hosts.
  evidence:
  - status: 200
    url: https://www.wagetap.com/
  - status: 200
    url: https://www.wagetap.com/sitemap-0.xml
  - status: 200
    url: https://dev.wagetap.com/
  - status: 404
    url: https://www.wagetap.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wagetap is an Australian consumer fintech app, backed by Y Combinator, that offers Wage Advance (access to up to $2,000 of your next pay for a one-time fee) and Bill Split (covering household bills repaid in instalments aligned to payday). It is operated by Digital Services Australia V Pty Ltd and Wagetap Lending Pty Ltd, authorised credit representatives, and uses Consumer Data Right bank data for eligibility checks. Wagetap does not publish a public developer API.
image: https://www.wagetap.com/assets/img/og_image.png
layout: provider
modified: '2026-12-24'
name: Wagetap
nav: Providers
network: true
overview: 'Wagetap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Earned Wage Access, Consumer Lending, and Australia.


  Wagetap''s developer surface includes documentation, engineering blog, FAQ, pricing, signup flow, support, and 8 more developer resources.'
plans:
- name: Wagetap Plans Pricing
  plan_count: 2
  slug: wagetap-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Wagetap Rate Limits
  slug: wagetap-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 19.5
      score: 14.2
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wagetap Domain Security
  slug: wagetap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wagetap
tags:
- Company
- Fintech
- Earned Wage Access
- Consumer Lending
- Australia
- Personal Finance
- Bill Payments
website: https://www.wagetap.com/
---
