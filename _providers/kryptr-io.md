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
  href: https://artifacts.apis.io/kryptr-io/security/kryptr-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kryptr-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kryptr-io/security/kryptr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kryptr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kryptr.io/
created: '2026-12-25'
description: kryptr.io provides multi‑currency crypto wallets accessible via a robust API. Developers can create wallets, manage seed phrases, query balances, initiate deposits and transfers, and receive signed webhooks across eleven networks including Bitcoin and TON. The platform emphasizes security, simplicity, and extensive documentation for integrating crypto payments into applications.
layout: provider
modified: '2026-12-25'
name: kryptr.io crypto wallets
nav: Providers
network: true
overview: kryptr.io crypto wallets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Wallets, and Payments.
random_paper: 25
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 19.5
      score: 14.2
      weight: 0.15
    base: 5.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.73
  coverage:
    artifact_dirs: 3
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: kryptr.io crypto wallets Domain Security
  slug: kryptr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: kryptr.io crypto wallets Vulnerability Disclosure
  slug: kryptr-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kryptr-io
tags:
- Company
- Cryptocurrency
- Wallets
- Payments
website: https://kryptr.io/
---
