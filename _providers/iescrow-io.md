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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/iescrow-io/llms/iescrow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iescrow-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/iescrow-io/well-known/iescrow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iescrow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/iescrow-io/hosts/iescrow-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iescrow-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/iescrow-io/vendors/iescrow-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iescrow-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iescrow.io/terms
- group: operate
  title: ''
  type: Support
  url: https://iescrow.io/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iescrow.io/privacy
- group: start
  title: ''
  type: Login
  url: https://iescrow.io/login
- group: auth
  href: https://artifacts.apis.io/iescrow-io/security/iescrow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iescrow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iescrow.io/
coverage:
  checked: '2026-11-12'
  detail: MCP endpoint https://api.iescrow.io/mcp returns 401 Unauthorized, indicating API access is gated behind authentication.
  evidence:
  - status: 401
    url: https://api.iescrow.io/mcp
  reason: auth-required
  state: gated
created: '2026-11-12'
description: iEscrow provides custodial escrow services for crypto, fiat, goods and services, enabling peer‑to‑peer and cross‑border settlements. Users can create private business rooms, set milestone payments, and involve an arbiter for dispute resolution, all secured by smart‑contract technology.
image: https://iescrow.io/og-iescrow.png
layout: provider
modified: '2026-11-12'
name: iEscrow
nav: Providers
network: true
overview: 'iEscrow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Escrow, Fintech, P2P, and Cross-Border.


  iEscrow''s developer surface includes support and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iescrow-io/iescrow-io-2026-12-08T215923.png
security:
- kind: domain-security
  name: iEscrow Domain Security
  slug: iescrow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iescrow-io
tags:
- Cryptocurrency
- Escrow
- Fintech
- P2P
- Cross-Border
- Services
- Company
website: https://iescrow.io/
---
