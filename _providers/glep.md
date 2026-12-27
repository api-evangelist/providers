---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  href: https://artifacts.apis.io/glep/plans/glep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glep-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/glep/llms/glep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glep-llms.txt
- group: other
  href: https://artifacts.apis.io/glep/hosts/glep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glep-hosts.yml
- group: other
  href: https://artifacts.apis.io/glep/vendors/glep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glep-vendors.yml
- group: auth
  href: https://artifacts.apis.io/glep/security/glep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glep.com
- group: company
  title: ''
  type: Blog
  url: https://glep.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://glep.com/pricing
- group: operate
  title: ''
  type: FAQ
  url: https://glep.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://glep.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://glep.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glep.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glep.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glephq/
- group: other
  title: ''
  type: X
  url: https://x.com/glephq
created: '2026-12-16'
description: Glep (operated as Glep Payments, with its Aida AI finance agent developed by Glep Labs) is a Y Combinator-backed AI-powered spend platform built for real estate businesses such as contractors, property managers and developers. It combines business banking, virtual and physical corporate cards, and expense management in one place, with spend limits, merchant controls, automated receipt matching, per-property spend tracking, multi-entity management and accounting integrations. No public developer API or API documentation is published on glep.com.
image: https://glep.com/og-image.png
layout: provider
modified: '2026-12-16'
name: Glep
nav: Providers
network: true
overview: 'Glep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Corporate Cards, Business Banking, and Expense Management.


  Glep''s developer surface includes engineering blog, pricing, FAQ, signup flow, and 11 more developer resources.'
plans:
- name: Glep Plans Pricing
  plan_count: 1
  slug: glep-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Glep Rate Limits
  slug: glep-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.4
      score: 9.4
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Glep Domain Security
  slug: glep-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: glep
tags:
- Company
- Fintech
- Corporate Cards
- Business Banking
- Expense Management
- Real Estate
- Spend Management
website: https://glep.com
---
