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
  href: https://artifacts.apis.io/littio/plans/littio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/littio-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/littio/llms/littio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/littio-llms.txt
- group: other
  href: https://artifacts.apis.io/littio/hosts/littio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/littio-hosts.yml
- group: other
  href: https://artifacts.apis.io/littio/vendors/littio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/littio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://littio.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://littio.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://littio.co/en/plans
- group: company
  title: ''
  type: Blog
  url: https://blog.littio.co/blog
- group: auth
  href: https://artifacts.apis.io/littio/security/littio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/littio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.littio.co/
coverage:
  checked: '2026-12-21'
  detail: No public API documentation or machine-readable contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.littio.co/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: Littio is a fintech platform offering a digital wallet and multi‑currency card that lets users hold, spend, and grow dollars, euros, pesos and crypto in one app. It provides global banking features such as ACH, IBAN, SEPA, and local payment methods across 190+ countries, with rewards, budgeting tools, and investment‑grade portfolios.
image: https://littio.co/og/inicio.png
layout: provider
modified: '2026-12-21'
name: Littio
nav: Providers
network: true
overview: 'Littio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Digital Wallet, Multi‑currency Card, and Global Payments.


  Littio''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Littio Plans Pricing
  plan_count: 3
  slug: littio-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Littio Domain Security
  slug: littio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: littio
tags:
- Company
- Fintech
- Digital Wallet
- Multi‑currency Card
- Global Payments
website: https://www.littio.co/
---
