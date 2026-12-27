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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aeondata-io/plans/aeondata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeondata-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aeondata-io/security/aeondata-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aeondata-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/aeondata-io/llms/aeondata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeondata-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/aeondata-io/well-known/aeondata-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aeondata-io-security.txt
- group: agent
  href: https://artifacts.apis.io/aeondata-io/well-known/aeondata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aeondata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aeondata-io/hosts/aeondata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aeondata-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://aeondata.io/signin
- group: auth
  href: https://artifacts.apis.io/aeondata-io/security/aeondata-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aeondata-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aeondata-io/security/aeondata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeondata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aeondata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aeondata.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://aeondata.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://aeondata.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://aeondata.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aeondata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aeondata.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://aeondata.io/contact
- group: other
  href: https://artifacts.apis.io/aeondata-io/privacy/aeondata-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeondata-io-privacy-policy.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the API host.
  evidence:
  - status: 0
    url: https://api.aeondata.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Aeon provides real-time, plain‑language data on insider trades, congressional transactions, fund holdings and federal contracts. Pull JSON feeds or use the API to get up‑to‑date filings from SEC, House, Senate, White House and USAspending sources. Free tier offers 500 daily requests, with paid plans for higher volume and faster latency. The service aims to make complex financial disclosures accessible to developers, analysts and AI assistants.
image: https://aeondata.io/og.png?v=1
layout: provider
modified: '2026-10-31'
name: Aeon
nav: Providers
network: true
overview: 'Aeon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Insider Trading, and Government.


  Aeon''s developer surface includes documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: Aeon Plans Pricing
  plan_count: 5
  slug: aeondata-io-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 13.3
      score: 27.4
      weight: 0.15
    base: 25.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeondata-io/aeondata-io-2026-12-08T091328.png
security:
- kind: domain-security
  name: Aeon Domain Security
  slug: aeondata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aeon Vulnerability Disclosure
  slug: aeondata-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aeondata-io
tags:
- Finance
- Data
- Insider Trading
- Government
website: https://aeondata.io/
---
