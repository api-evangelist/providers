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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/finlens/plans/finlens-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finlens-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/finlens/llms/finlens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finlens-llms.txt
- group: auth
  href: https://artifacts.apis.io/finlens/well-known/finlens-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finlens-sandbox-security.txt
- group: auth
  href: https://artifacts.apis.io/finlens/well-known/finlens-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finlens-app-security.txt
- group: agent
  href: https://artifacts.apis.io/finlens/well-known/finlens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finlens-well-known.yml
- group: other
  href: https://artifacts.apis.io/finlens/hosts/finlens-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finlens-hosts.yml
- group: other
  href: https://artifacts.apis.io/finlens/vendors/finlens-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finlens-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.finlens.app/signup
- group: auth
  href: https://artifacts.apis.io/finlens/security/finlens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finlens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finlens.app
- group: docs
  title: ''
  type: Documentation
  url: https://www.finlens.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finlens.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finlens.app/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.finlens.app/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.finlens.app/founders-pricing
created: '2026-12-16'
description: Finlens is an AI‑powered accounting co‑pilot that syncs with QuickBooks, automates categorization, accruals, and GAAP‑ready bookkeeping. The platform offers tools for expense tracking, tax filing, and financial management, positioning itself as an extended team for businesses seeking streamlined, intelligent finance operations. It emphasizes fast, accurate data handling and integrates with popular accounting software to reduce manual effort and improve financial insight.
image: https://cdn.prod.website-files.com/66fc7305f606861e28af203d/6a4c99a99a9a61a8b32e47ff_finlens-og-landscape.png
layout: provider
modified: '2026-12-16'
name: Finlens
nav: Providers
network: true
overview: 'Finlens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Artificial Intelligence, QuickBooks, and Finance.


  Finlens'' developer surface includes signup flow, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Finlens Plans Pricing
  plan_count: 3
  slug: finlens-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 22.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finlens Domain Security
  slug: finlens-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: finlens
tags:
- Company
- Accounting
- Artificial Intelligence
- QuickBooks
- Finance
website: https://finlens.app
---
