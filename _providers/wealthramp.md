---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- group: other
  href: https://artifacts.apis.io/wealthramp/hosts/wealthramp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wealthramp-hosts.yml
- group: other
  href: https://artifacts.apis.io/wealthramp/vendors/wealthramp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wealthramp-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://wealthramp.com/user/login/
- group: auth
  href: https://artifacts.apis.io/wealthramp/security/wealthramp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthramp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wealthramp.com/
- group: company
  title: ''
  type: Blog
  url: https://wealthramp.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://wealthramp.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wealthramp.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wealthramp.com/privacy-policy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wealthramp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wealthramp/
coverage:
  checked: '2026-12-24'
  detail: Wealthramp's site (wealthramp.com, a consumer-to-fiduciary-advisor matching service) links no developer, API or docs surface, contract discovery on wealthramp.com, quiz.wealthramp.com and api.wealthramp.com found no OpenAPI, AsyncAPI, GraphQL or MCP endpoint, api.wealthramp.com did not answer, and no Wealthramp GitHub org or published contract turned up in search.
  evidence:
  - status: 200
    url: https://wealthramp.com/
  - status: 200
    url: https://wealthramp.com/terms-and-conditions/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wealthramp (Wealthramp Inc.) is a US matching service that connects consumers with vetted, fee-only fiduciary financial advisors. Founded by investor advocate and PBS MoneyTrack host Pam Krueger, it made its first match in 2018. It covers planning needs such as retirement, tax-focused planning, divorce, windfalls, estate and legacy, employee stock options and Social Security. Wealthramp is paid only when a consumer chooses to work with a recommended advisor. It runs the Friends Talk Money podcast. No public API or developer portal was found on its site.
layout: provider
modified: '2026-12-24'
name: Wealthramp
nav: Providers
network: true
overview: 'Wealthramp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Financial Advisors, Fiduciary, and Wealth Management.


  Wealthramp''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Wealthramp Plans Pricing
  plan_count: 0
  slug: wealthramp-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Wealthramp Rate Limits
  slug: wealthramp-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wealthramp Domain Security
  slug: wealthramp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wealthramp
tags:
- Company
- Financial Services
- Financial Advisors
- Fiduciary
- Wealth Management
- Personal Finance
- Fintech
website: https://wealthramp.com/
---
