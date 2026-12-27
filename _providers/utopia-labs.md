---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/utopia-labs/security/utopia-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utopia-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/utopia-labs/well-known/utopia-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/utopia-labs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/utopia-labs/llms/utopia-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utopia-labs-llms.txt
- group: company
  title: ''
  type: Website
  url: https://utopialabs.com
created: '2026-07-17'
description: Utopia Labs was a stablecoin payments and finance-operations platform for crypto-native teams and DAOs, covering payments, payroll, invoicing, and approval workflows, backed by Paradigm. Coinbase acquired Utopia Labs Corp. on November 13, 2024, and the team joined Base to build onchain payments into Coinbase Wallet. The company no longer operates independently and publishes no public API surface — utopialabs.com returns 404 and its former docs, api, and app subdomains no longer resolve.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/utopia-labs.png
layout: provider
modified: '2026-07-21'
name: Utopia Labs
nav: Providers
network: true
overview: Utopia Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Fintech, Stablecoins, Payments, and DAO.
random_paper: 1
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/utopia-labs/utopia-labs-2026-09-02T165247.png
security:
- kind: domain-security
  name: Utopia Labs Domain Security
  slug: utopia-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: utopia-labs
tags:
- Company
- Crypto Fintech
- Stablecoins
- Payments
- DAO
- Payroll
- Acquired
website: https://utopialabs.com
---
