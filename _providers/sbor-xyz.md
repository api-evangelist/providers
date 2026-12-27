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
- group: agent
  href: https://artifacts.apis.io/sbor-xyz/llms/sbor-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sbor-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/sbor-xyz/hosts/sbor-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sbor-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/sbor-xyz/vendors/sbor-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sbor-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sbor.xyz/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sbor.xyz/privacy.html
- group: auth
  href: https://artifacts.apis.io/sbor-xyz/security/sbor-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sbor-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sbor.xyz/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.sbor.xyz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SBOR (Standard Bitcoin Offered Rate) provides a reference rate for Bitcoin‑backed credit, aggregating data from multiple markets and blockchain networks. It offers real‑time borrowing and supply rates, methodology documentation, white papers, and API endpoints for developers to integrate rate data into financial applications, DeFi platforms, and AI agents. The service emphasizes transparency, multi‑chain coverage, and open access to rate history and methodology.
image: https://sbor.xyz/og.png?v=3
layout: provider
modified: '2026-11-23'
name: SBOR
nav: Providers
network: true
overview: SBOR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, Rate, and DeFi.
random_paper: 6
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SBOR Domain Security
  slug: sbor-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sbor-xyz
tags:
- Finance
- Cryptocurrency
- Rate
- DeFi
website: https://sbor.xyz/
---
