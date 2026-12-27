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
  href: https://artifacts.apis.io/spennyapp-com/hosts/spennyapp-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spennyapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spennyapp-com/vendors/spennyapp-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spennyapp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spennyapp-com/security/spennyapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spennyapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spennyapp.com/
- group: company
  title: ''
  type: About
  url: https://spennyapp.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://spennyapp.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spennyapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spennyapp.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spennyapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spenny/
- group: other
  title: ''
  type: X
  url: https://twitter.com/spennyapp
coverage:
  checked: '2026-12-23'
  detail: Spenny (Spenny Fintech Private Limited) is a consumer round-up savings app whose site links only About, FAQ, Terms, Privacy and app-store downloads, with no developer docs; its GitHub org holds only a fork and a copy of Firecrawl's OpenAPI, not a Spenny contract.
  evidence:
  - status: 200
    url: https://spennyapp.com/
  - status: 200
    url: https://spennyapp.com/faqs
  - status: 200
    url: https://raw.githubusercontent.com/Spennyapp/cubic-test/main/apps/api/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Spenny is an Indian consumer fintech app, operated by Spenny Fintech Private Limited, that automatically rounds up everyday spending made via cards, UPI or netbanking and invests the spare change into digital gold or mutual funds, positioning itself as an online piggy bank (Gullak) with Autopay-driven automatic savings, SIPs and one-time lump-sum investments. It is backed by Y Combinator and publishes no public developer API.
image: https://spennyapp.com/favicon.png
layout: provider
modified: '2026-12-23'
name: Spenny
nav: Providers
network: true
overview: 'Spenny is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Finance, Micro Savings, Investment, and Mutual Funds.


  Spenny''s developer surface includes FAQ and 10 more developer resources.'
plans:
- name: Spenny Plans Pricing
  plan_count: 0
  slug: spennyapp-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Spenny Rate Limits
  slug: spennyapp-com-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spenny Domain Security
  slug: spennyapp-com-domain-security
  summary_line: TLSv1.3
slug: spennyapp-com
tags:
- Company
- Personal Finance
- Micro Savings
- Investment
- Mutual Funds
- Digital Gold
- Fintech
- India
website: https://spennyapp.com/
---
