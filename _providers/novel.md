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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/novel/hosts/novel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/novel-hosts.yml
- group: other
  href: https://artifacts.apis.io/novel/vendors/novel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/novel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/novel/security/novel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trynovel.com/
coverage:
  detail: The company's own host www.trynovel.com (Webflow proxy, DNS resolves) failed TLS handshake on repeated GETs from this pass and from the pre-flight dossier; no live page could be read. Identity was established from the provider's own YC company and launch pages and from the June 2024 Wayback snapshot of the company's own homepage.
  evidence:
  - status: 0
    url: https://www.trynovel.com/
  - status: 0
    url: https://trynovel.com/
  - status: 200
    url: https://web.archive.org/web/20240619131737/https://www.trynovel.com/
  - status: 200
    url: https://www.ycombinator.com/companies/jumpstart
  - status: 200
    url: https://www.ycombinator.com/launches/HIf-novel-your-international-business-bank-account
  reason: website-unreachable
  state: unreadable
created: '2026-12-23'
description: Novel Financial, Inc. is a Y Combinator-backed fintech company (YC S20, originally launched as Jumpstart) based in Minneapolis that offered an international business bank account platform aimed at global founders and SMBs. According to the company's own marketing copy on www.trynovel.com (archived June 2024), Novel paired a U.S. business checking account — banking services provided by Five Star Bank, Member FDIC — with 100+ multi-currency wallets, cross-border transfers, physical and virtual debit cards, mobile check deposit, Apple/Google Pay wallets, and direct Xero/QuickBooks integrations, serving ecommerce brands, agencies, consultancies, freelancers and investors. The service supported beneficial owners of U.S. businesses in 165+ countries outside its unsupported-countries list. The primary host www.trynovel.com did not complete a TLS handshake during this profiling pass and is recorded as unreachable.
layout: provider
modified: '2026-12-25'
name: Novel
nav: Providers
network: true
overview: Novel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Business Banking, Multi-Currency, and International Payments.
random_paper: 28
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 19.5
      score: 2.5
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novel Domain Security
  slug: novel-domain-security
  summary_line: DNSSEC · DMARC
slug: novel
tags:
- Company
- Fintech
- Business Banking
- Multi-Currency
- International Payments
- Debit Cards
- Small Business
- Y Combinator
website: https://www.trynovel.com/
---
