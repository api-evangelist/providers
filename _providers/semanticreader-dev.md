---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Semantic Reader Agentic Access
  operation_count: 3
  slug: semanticreader-dev-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: API providing health and code intelligence endpoints.
  name: Semantic Reader API
  slug: semantic-reader-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/semanticreader-dev/agentic-access/semanticreader-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semanticreader-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/semanticreader-dev/plans/semanticreader-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semanticreader-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/semanticreader-dev/rules/semanticreader-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/semanticreader-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/semanticreader-dev/errors/semanticreader-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/semanticreader-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/semanticreader-dev/conformance/semanticreader-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semanticreader-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/semanticreader-dev/llms/semanticreader-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semanticreader-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/semanticreader-dev/mcp/semanticreader-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/semanticreader-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/semanticreader-dev/hosts/semanticreader-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semanticreader-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/semanticreader-dev/vendors/semanticreader-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/semanticreader-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://semanticreader.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://semanticreader.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://semanticreader.dev/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://semanticreader.dev/docs
- group: auth
  href: https://artifacts.apis.io/semanticreader-dev/security/semanticreader-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semanticreader-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semanticreader.dev/
created: '2026-11-24'
description: Semantic Reader provides compiler‑backed intelligence for AI coding agents. It lets agents query TypeScript and JavaScript codebases via a lightweight MCP or HTTP API, returning focused evidence such as symbols, types, callers, references, diagnostics and change impact without indexing or persisting repositories. The service offers a free tier for basic queries and paid bundles for deeper analysis, targeting developers building AI‑augmented tooling.
image: https://semanticreader.dev/og.svg
layout: provider
mcp_servers:
- description: Remote MCP server at semanticreader.dev.
  name: Semantic Reader MCP Server
  slug: semanticreader-dev-mcp-yml
modified: '2026-11-24'
name: Semantic Reader
nav: Providers
network: true
overview: 'Semantic Reader is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Compilers, Code, TypeScript, and JavaScript.


  The Semantic Reader catalog on APIs.io includes 1 Spectral governance ruleset.


  Semantic Reader''s developer surface includes pricing, API reference, and 13 more developer resources.'
plans:
- name: Semantic Reader Plans Pricing
  plan_count: 2
  slug: semanticreader-dev-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Semantic Reader API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: semanticreader-dev-rules
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 19.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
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
  name: Semantic Reader Domain Security
  slug: semanticreader-dev-domain-security
  summary_line: TLSv1.3
slug: semanticreader-dev
tags:
- Artificial Intelligence
- Compilers
- Code
- TypeScript
- JavaScript
- Developer Tools
website: https://semanticreader.dev/
---
