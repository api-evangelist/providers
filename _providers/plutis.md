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
  href: https://artifacts.apis.io/plutis/hosts/plutis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plutis-hosts.yml
- group: auth
  href: https://artifacts.apis.io/plutis/security/plutis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plutis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plutis.io/
coverage:
  checked: '2026-12-23'
  detail: 'Plutis (YC W23, launched as a mental healthcare app) publishes no developer docs or contract: the plutis.io apex does not answer over HTTPS, www.plutis.io serves only the Market Leap POS sign-in shell for every path, and api.plutis.io returns 404 at its root, while the plutis.io backend hosts named in that web client are private and were not called.'
  evidence:
  - status: 200
    url: https://www.plutis.io/
  - status: 200
    url: https://www.plutis.io/llms.txt
  - status: 404
    url: https://api.plutis.io/
  - status: null
    url: https://plutis.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Plutis is a Y Combinator (Winter 2023) company founded in 2022 by Kamil Ali and Asim Hirji in San Francisco, launched as an on-demand mental healthcare platform with an iOS app pairing specialized providers with AI-based coaching. Its domain www.plutis.io now serves the sign-in screen of the Market Leap POS business dashboard, whose web client routes card refunds through a Plutis payment gateway on plutis.io hosts. Plutis publishes no public developer program, API documentation or machine-readable contract.
layout: provider
modified: '2026-12-23'
name: Plutis
nav: Providers
network: true
overview: Plutis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Healthcare, Payments, and Point-of-Sale.
random_paper: 33
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.81
  coverage:
    artifact_dirs: 6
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
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plutis Domain Security
  slug: plutis-domain-security
  summary_line: no transport/DNS hardening detected
slug: plutis
tags:
- Company
- Mental Health
- Healthcare
- Payments
- Point-of-Sale
- Y Combinator
website: https://www.plutis.io/
---
