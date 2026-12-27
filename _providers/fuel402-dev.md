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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fuel402-dev/llms/fuel402-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fuel402-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/fuel402-dev/well-known/fuel402-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fuel402-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/fuel402-dev/hosts/fuel402-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fuel402-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/fuel402-dev/vendors/fuel402-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fuel402-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fuel402-dev/security/fuel402-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuel402-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fuel402.dev/
coverage:
  checked: '2026-12-25'
  detail: The provider's website does not offer any public API documentation or developer program.
  evidence:
  - status: 200
    url: https://fuel402.dev/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Fuel402 provides a free, read‑only MCP toolbox for AI agents to safely interact with x402 payment‑required services. It offers tools to discover paid APIs, inspect payment headers, verify USDC transactions on Base and Base Sepolia, and check wallet balances, all without requiring accounts or keys. The platform is open‑source, keyless, and designed to let agents “look before they pay,” ensuring transparency and security in automated payment flows.
image: https://fuel402.dev/opengraph-image?fc910f8962c4813c
layout: provider
modified: '2026-12-24'
name: Fuel402
nav: Providers
network: true
overview: Fuel402 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Payments, Artificial Intelligence, and USDC.
random_paper: 22
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.64
      facet: regulatory
      mean: 19.5
      score: 1.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fuel402 Domain Security
  slug: fuel402-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fuel402-dev
tags:
- Company
- MCP
- Payments
- Artificial Intelligence
- USDC
website: https://fuel402.dev/
---
