---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/alkemata-com/conventions/alkemata-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alkemata-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/alkemata-com/conventions/alkemata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alkemata-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alkemata-com/authentication/alkemata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alkemata-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/alkemata-com/errors/alkemata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alkemata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alkemata-com/conformance/alkemata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alkemata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alkemata-com/llms/alkemata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alkemata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/alkemata-com/mcp/alkemata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alkemata-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alkemata-com/well-known/alkemata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alkemata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/alkemata-com/hosts/alkemata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alkemata-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/alkemata-com/security/alkemata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkemata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alkemata.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alkemata.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://alkemata.com/connect-ai-agent-alkemata-mcp/
- group: other
  href: https://artifacts.apis.io/alkemata-com/privacy/alkemata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alkemata-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: All probed spec endpoints returned 404 or no response, and the documented API reference URL also returned 404, indicating no machine‑readable specification is publicly available.
  evidence:
  - status: 404
    url: https://exchange.alkemata.com/openapi.json
  - status: 404
    url: https://exchange.alkemata.com/api-docs
  - status: 404
    url: https://exchange.alkemata.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Alkemata examines how technology can strengthen human capability and improve institutions. It provides practical analysis of human‑centred AI, public technology, science and engineering—focused on capability, accountability and real‑world implementation. The organization explores, understands, and shapes technology to benefit society.
image: https://alkemata.com/wp-content/uploads/2025/11/logo2.png
layout: provider
mcp_servers:
- description: Remote MCP server at projects.alkemata.com.
  name: Alkemata MCP Server
  slug: alkemata-com-mcp-yml
modified: '2026-11-01'
name: Alkemata
nav: Providers
network: true
overview: 'Alkemata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Human-Centred, Technology, Public, and Institutions.


  Alkemata''s developer surface includes authentication, getting-started guide, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alkemata-com/alkemata-com-2026-12-08T191946.png
security:
- kind: authentication
  name: Alkemata Authentication
  slug: alkemata-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alkemata Domain Security
  slug: alkemata-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: alkemata-com
tags:
- Artificial Intelligence
- Human-Centred
- Technology
- Public
- Institutions
website: https://alkemata.com/
---
