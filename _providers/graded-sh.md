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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Graded Agentic Access
  operation_count: 1
  slug: graded-sh-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://graded.sh
  baseurl_source: declared
  description: The Services API from Graded — 1 operation(s) for services.
  name: Graded Services API
  slug: graded-sh-services-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/graded-sh/agentic-access/graded-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/graded-sh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/graded-sh/rules/graded-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/graded-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/graded-sh/conformance/graded-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graded-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/graded-sh/llms/graded-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graded-sh-llms.txt
- group: build
  href: https://artifacts.apis.io/graded-sh/mcp/graded-sh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/graded-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/graded-sh/mcp/graded-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/graded-sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/graded-sh/well-known/graded-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graded-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/graded-sh/hosts/graded-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graded-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/graded-sh/vendors/graded-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graded-sh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/graded-sh/authentication/graded-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graded-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/graded-sh/security/graded-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graded-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graded.sh/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://graded.sh/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Graded provides a quality‑graded index and paid gateway for the AI agent economy. It lets software agents pay for a single HTTP request in USDC without signup or API keys. The service continuously probes and grades APIs, offering a single endpoint that aggregates upstream services with a 25% markup and a $0.005 floor per call. Backed by the Linux Foundation and partners like Visa, Stripe, Google, and AWS, Graded aims to simplify agent‑driven API consumption and ensure reliable payment handling.
layout: provider
mcp_servers:
- description: Remote MCP server at graded.sh.
  name: Graded MCP Server
  slug: graded-sh-mcp-yml
modified: '2026-11-10'
name: Graded
nav: Providers
network: true
overview: 'Graded publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Services API. Tagged areas include Company, Artificial Intelligence, Payments, Gateways, and API-Index.


  The Graded catalog on APIs.io includes 1 Spectral governance ruleset.


  Graded''s developer surface includes authentication and 12 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Graded API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: graded-sh-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 26.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.92
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 17.9
    discoverability: 81.7
    operational_transparency: 0.0
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/graded-sh/graded-sh-2026-12-08T213048.png
security:
- kind: authentication
  name: Graded Authentication
  slug: graded-sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Graded Domain Security
  slug: graded-sh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: graded-sh
tags:
- Company
- Artificial Intelligence
- Payments
- Gateways
- API-Index
- Agent Economy
website: https://graded.sh/
---
