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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ShipDapp API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ShipDapp API
  slug: shipdapp-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/shipdapp-com/rules/shipdapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shipdapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shipdapp-com/vocabulary/shipdapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipdapp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shipdapp-com/conformance/shipdapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipdapp-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/shipdapp-com/hosts/shipdapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipdapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipdapp-com/vendors/shipdapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipdapp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shipdapp-com/security/shipdapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipdapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipdapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.shipdapp.com/llm.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipdapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipdapp.com/privacy
- group: company
  title: ''
  type: About
  url: https://shipdapp.com/about
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.shipdapp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShipDapp is a decentralized app hosting platform built on Solana and Akash, enabling developers and AI agents to ship Dockerized applications instantly to a peer‑to‑peer cloud. It provides an MCP server for AI integration, a web IDE terminal, and crypto‑native billing, offering persistent hosting without traditional cloud lock‑in.
image: https://shipdapp.com/og-image.png
layout: provider
modified: '2026-11-24'
name: ShipDapp
nav: Providers
network: true
overview: 'ShipDapp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decentralized, Hosting, Artificial Intelligence, and Solana.


  The ShipDapp catalog on APIs.io includes 1 Spectral governance ruleset.


  ShipDapp''s developer surface includes documentation and 10 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: ShipDapp API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: shipdapp-com-rules
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShipDapp Domain Security
  slug: shipdapp-com-domain-security
  summary_line: TLSv1.3
slug: shipdapp-com
tags:
- Company
- Decentralized
- Hosting
- Artificial Intelligence
- Solana
website: https://shipdapp.com/
---
