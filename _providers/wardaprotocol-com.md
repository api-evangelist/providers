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
  href: https://artifacts.apis.io/wardaprotocol-com/llms/wardaprotocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wardaprotocol-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wardaprotocol-com/well-known/wardaprotocol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wardaprotocol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wardaprotocol-com/hosts/wardaprotocol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wardaprotocol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wardaprotocol-com/vendors/wardaprotocol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wardaprotocol-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/wardaprotocol-com/packages/wardaprotocol-com-packages.yml
  title: ''
  type: SDKs
  url: packages/wardaprotocol-com-packages.yml
- group: build
  href: https://artifacts.apis.io/wardaprotocol-com/packages/wardaprotocol-com-packages.yml
  title: ''
  type: Packages
  url: packages/wardaprotocol-com-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.wardaprotocol.com/sandbox
- group: auth
  href: https://artifacts.apis.io/wardaprotocol-com/security/wardaprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wardaprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wardaprotocol.com/
- group: auth
  href: https://artifacts.apis.io/wardaprotocol-com/security/wardaprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wardaprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wardaprotocol.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://wardaprotocol.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Warda Protocol provides a decentralized financial infrastructure that enables autonomous AI agents to receive and spend money on blockchain networks without granting them unlimited authority. The platform offers a testnet grant system, configurable payment limits, and a covenant‑based protocol that enforces spending rules on‑chain. Developers can integrate the protocol via npm packages, CLI tools, and API endpoints to build AI‑driven financial applications.
layout: provider
modified: '2026-11-28'
name: Warda Protocol
nav: Providers
network: true
overview: 'Warda Protocol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Decentralized, Payments, and Blockchain.


  Warda Protocol''s developer surface includes sandbox and 10 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 19.5
      score: 2.9
      weight: 0.15
    base: 7.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Warda Protocol Domain Security
  slug: wardaprotocol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wardaprotocol-com
tags:
- Finance
- Artificial Intelligence
- Decentralized
- Payments
- Blockchain
website: https://www.wardaprotocol.com/
---
