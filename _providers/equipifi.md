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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.equipifi.com/
- group: agent
  href: https://artifacts.apis.io/equipifi/well-known/equipifi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/equipifi-well-known.yml
- group: other
  href: https://artifacts.apis.io/equipifi/hosts/equipifi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equipifi-hosts.yml
- group: other
  href: https://artifacts.apis.io/equipifi/vendors/equipifi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/equipifi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.equipifi.com/terms-of-use?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.equipifi.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://www.equipifi.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.equipifi.com/blog
- group: auth
  href: https://artifacts.apis.io/equipifi/security/equipifi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/equipifi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/equipifi/security/equipifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equipifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.equipifi.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: error
    url: https://api.equipifi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Equipifi provides a flexible payments platform enabling financial institutions to offer buy‑now‑pay‑later, installment loans, and other flexible financing solutions across digital banking experiences. The platform includes white‑labelled BNPL, debit‑card financing, loan management, risk analytics, marketing tools, and integration guides for core banking systems, helping banks expand revenue and improve customer engagement.
image: https://www.equipifi.com/hubfs/featured-image.png
layout: provider
modified: '2026-12-01'
name: Equipifi
nav: Providers
network: true
overview: 'Equipifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Payments, Buy Now Pay Later, Banking, and Platform.


  Equipifi''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 20.4
      score: 12.5
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Equipifi Domain Security
  slug: equipifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Equipifi Trust Center
  slug: equipifi-trust-center
  summary_line: SOC 2
slug: equipifi
tags:
- Finance
- Payments
- Buy Now Pay Later
- Banking
- Platform
website: https://www.equipifi.com
---
