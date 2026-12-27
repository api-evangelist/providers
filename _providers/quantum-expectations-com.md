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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/quantum-expectations-com/llms/quantum-expectations-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantum-expectations-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/quantum-expectations-com/mcp/quantum-expectations-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quantum-expectations-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/quantum-expectations-com/hosts/quantum-expectations-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantum-expectations-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantum-expectations-com/vendors/quantum-expectations-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quantum-expectations-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quantum-expectations-com/security/quantum-expectations-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantum-expectations-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantum-expectations.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.quantum-expectations.com/overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quantum-expectations.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quantum-expectations.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.quantum-expectations.com/support
coverage:
  checked: '2026-11-22'
  detail: No machine-readable API contract found; site provides only educational content.
  evidence:
  - status: 404
    url: https://www.quantum-expectations.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-22'
description: Quantum Expectations provides an educational web tool that visualizes quantum computing error rates and qubit limits. It offers interactive heatmaps, hardware data, and explanations of quantum error sources, helping researchers and enthusiasts understand the practical constraints of current quantum hardware. The site includes detailed overviews, guided analyses, and links to scientific publications, aiming to demystify quantum computing performance and guide future developments.
image: https://www.quantum-expectations.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.quantum-expectations.com.
  name: Quantum Expectations MCP Server
  slug: quantum-expectations-com-mcp-yml
modified: '2026-11-22'
name: Quantum Expectations
nav: Providers
network: true
overview: 'Quantum Expectations is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Computing, Error Analysis, and Quantum Hardware.


  Quantum Expectations'' developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: first-party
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
  name: Quantum Expectations Domain Security
  slug: quantum-expectations-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantum-expectations-com
tags:
- Quantum Computing
- Error Analysis
- Quantum Hardware
website: https://quantum-expectations.com/
---
