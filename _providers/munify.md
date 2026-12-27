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
api_count: 1
apis:
- description: Cross‑border payments API providing endpoints for transfers, accounts, and card issuance.
  name: Munify API
  slug: munify-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/munify/hosts/munify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/munify-hosts.yml
- group: other
  href: https://artifacts.apis.io/munify/vendors/munify-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/munify-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.munify.ai/legal/terms-and-conditions
- group: company
  title: ''
  type: Blog
  url: https://www.munify.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xp.munify.ai/docs/cross-border/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xp.munify.ai/
- group: auth
  href: https://artifacts.apis.io/munify/security/munify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/munify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://munify.ai
coverage:
  checked: '2026-12-22'
  detail: Documentation pages are served as a JavaScript‑rendered SPA, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://docs.xp.munify.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: Munify is a cross‑border neobank offering instant, low‑fee global money transfers, multi‑currency accounts, non‑custodial wallets, and USDC‑backed virtual cards. Backed by Y‑Combinator, it provides APIs for sending, receiving, payouts, and card issuance, targeting freelancers, businesses, and individuals seeking fast, secure, blockchain‑enabled payments worldwide.
image: https://cdn.prod.website-files.com/67fe5304b99896d555ae8287/6810e15bfbac413e5464e589_Home%20-%20OG%20Image.jpg
layout: provider
modified: '2026-12-22'
name: Munify
nav: Providers
network: true
overview: 'Munify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, and Neobank.


  Munify''s developer surface includes engineering blog, getting-started guide, documentation, and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 20.4
      score: 4.8
      weight: 0.15
    base: 11.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Munify Domain Security
  slug: munify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: munify
tags:
- Company
- Fintech
- Payments
- Neobank
website: https://munify.ai
---
