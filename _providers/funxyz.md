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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API details are not accessible without authentication; the provider requires login to view any API documentation.
  name: Fun.xyz API
  slug: funxyz-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/funxyz/llms/funxyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funxyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/funxyz/well-known/funxyz-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/funxyz-support-security.txt
- group: auth
  href: https://artifacts.apis.io/funxyz/well-known/funxyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/funxyz-security.txt
- group: agent
  href: https://artifacts.apis.io/funxyz/well-known/funxyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/funxyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/funxyz/hosts/funxyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/funxyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/funxyz/vendors/funxyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/funxyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fun.xyz/terms
- group: operate
  title: ''
  type: Support
  url: https://support.fun.xyz/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fun.xyz/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fun.xyz/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fun.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/funxyz/security/funxyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funxyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fun.xyz/
coverage:
  checked: '2026-12-02'
  detail: Docs require login before any API details are visible, blocking public access.
  evidence:
  - status: 200
    url: https://docs.fun.xyz/login?redirect=%2F
  reason: auth-required
  state: gated
created: '2026-12-02'
description: Fun.xyz is a modern payments and fintech infrastructure platform offering crypto and fiat deposit, withdrawal, orchestration, and checkout solutions. The company builds a unified layer for digital assets and traditional money, enabling instant, programmable financial services globally. With offices in New York City and Singapore, Fun.xyz serves fintech, DeFi, trading, and sports‑gaming industries, focusing on secure, scalable infrastructure for modern capital markets.
image: https://cdn.prod.website-files.com/6970dab74440547b6c673f52/69d8049717c2a93c819df420_fun-og-image.jpg
layout: provider
modified: '2026-12-02'
name: Fun.xyz
nav: Providers
network: true
overview: 'Fun.xyz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Cryptocurrency, and Infrastructure.


  Fun.xyz''s developer surface includes support, documentation, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 19.5
      score: 22.0
      weight: 0.15
    base: 12.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/funxyz/funxyz-2026-12-08T211107.png
security:
- kind: domain-security
  name: Fun.xyz Domain Security
  slug: funxyz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: funxyz
tags:
- Fintech
- Payments
- Cryptocurrency
- Infrastructure
website: https://fun.xyz/
---
