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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/moneco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/moneco/hosts/moneco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moneco-hosts.yml
- group: other
  href: https://artifacts.apis.io/moneco/vendors/moneco-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moneco-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moneco.app/tos/
- group: company
  title: ''
  type: Blog
  url: https://www.moneco.app/blog/
- group: auth
  href: https://artifacts.apis.io/moneco/security/moneco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moneco.app/
coverage:
  checked: '2026-12-22'
  detail: No public developer documentation or API specification was found on moneco.app or its subdomains.
  evidence:
  - status: 0
    url: https://api.moneco.app/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Moneco provides an international digital banking platform offering accounts in euros (IBAN) and US dollars, a Visa virtual card, and crypto wallets for USDC and USDT. Users can top‑up via mobile money, receive cross‑border payments, and manage transfers, all through a multilingual web app. Backed by Y‑Combinator, Moneco aims to simplify global finance for individuals and businesses, supporting multiple currencies, seamless card issuance, and crypto integration.
image: https://storage.googleapis.com/monecocmsfiles/phone_render_homepage_5c7456bfaf/phone_render_homepage_5c7456bfaf.png
layout: provider
modified: '2026-12-22'
name: Moneco
nav: Providers
network: true
overview: 'Moneco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Money and Crypto Wallet.


  Moneco''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 7.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 39.3
    operational_transparency: 0.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moneco Domain Security
  slug: moneco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moneco
tags:
- Mobile Money
- Crypto Wallet
website: https://moneco.app/
---
