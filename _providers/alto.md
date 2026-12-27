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
- group: company
  title: ''
  type: Blog
  url: https://www.altoira.com/insights
- group: agent
  href: https://artifacts.apis.io/alto/llms/alto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alto-llms.txt
- group: commercial
  href: https://artifacts.apis.io/alto/plans/alto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alto-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/alto/well-known/alto-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alto-status-security.txt
- group: agent
  href: https://artifacts.apis.io/alto/well-known/alto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alto-well-known.yml
- group: other
  href: https://artifacts.apis.io/alto/hosts/alto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alto-hosts.yml
- group: other
  href: https://artifacts.apis.io/alto/vendors/alto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alto-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.altoira.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.altoira.com/help-center
- group: operate
  title: ''
  type: StatusPage
  url: https://status.altoira.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altoira.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.altoira.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.altoira.com/news
- group: auth
  href: https://artifacts.apis.io/alto/security/alto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.altoira.com/
- group: commercial
  href: https://artifacts.apis.io/alto/terms/alto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alto/privacy/alto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alto/eligibility/alto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alto-eligibility.yml
created: '2026-09-24'
description: Alto provides a platform that enables private wealth advisors, financial institutions, issuers, and individual investors to access private market investments—such as private equity, venture capital, real estate, and infrastructure—through self‑directed retirement accounts (IRAs). The service includes a curated marketplace, a private deal room for retirement‑capital funded deals, and infrastructure for enterprises to embed retirement‑account investing. Alto operates as a chartered trust company and registered broker‑dealer to facilitate compliance and custody for these alternative allocations.
layout: provider
modified: '2026-10-06'
name: Alto
nav: Providers
network: true
overview: 'Alto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Private Markets, Retirement Accounts, IRA, Wealth Advisors, and Issuers.


  Alto''s developer surface includes engineering blog, support, pricing, and 15 more developer resources.'
plans:
- name: Alto Plans Pricing
  plan_count: 2
  slug: alto-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 21.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 21.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alto/alto-2026-10-11T093743.png
security:
- kind: domain-security
  name: Alto Domain Security
  slug: alto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: alto
tags:
- Private Markets
- Retirement Accounts
- IRA
- Wealth Advisors
- Issuers
- Self-Directed Investing
- Alternative Investments
website: https://www.altoira.com/
---
