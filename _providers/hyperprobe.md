---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hyperprobe.co/pricing
- group: commercial
  href: https://artifacts.apis.io/hyperprobe/plans/hyperprobe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperprobe-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hyperprobe.co/resources/blog/
- group: company
  title: ''
  type: Website
  url: https://hyperprobe.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hyperprobe.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hyperprobe.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hyperprobe.co/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.hyperprobe.co
- group: build
  href: https://artifacts.apis.io/hyperprobe/packages/hyperprobe-packages.yml
  title: ''
  type: SDKs
  url: packages/hyperprobe-packages.yml
- group: build
  href: https://artifacts.apis.io/hyperprobe/packages/hyperprobe-packages.yml
  title: ''
  type: Packages
  url: packages/hyperprobe-packages.yml
- group: agent
  href: https://artifacts.apis.io/hyperprobe/mcp/hyperprobe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hyperprobe-mcp.yml
- group: build
  href: https://artifacts.apis.io/hyperprobe/cli/hyperprobe-cli.yml
  title: ''
  type: CLI
  url: cli/hyperprobe-cli.yml
- group: agent
  href: https://artifacts.apis.io/hyperprobe/llms/hyperprobe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperprobe-llms.txt
- group: agent
  href: https://artifacts.apis.io/hyperprobe/well-known/hyperprobe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperprobe-well-known.yml
- group: design
  href: https://artifacts.apis.io/hyperprobe/conformance/hyperprobe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperprobe-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hyperprobe/security/hyperprobe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperprobe-domain-security.yml
created: '2026-07-17'
description: Hyperprobe is a runtime data platform for AI-native software development, built by a San Francisco team in Y Combinator's Summer 2026 batch. It lets developers and coding agents (Cursor, Claude Code, Codex, opencode, Windsurf) set live, non-breaking breakpoints in running production services directly from the IDE — capturing exact variable snapshots, injecting logs, and tracing call stacks without pausing threads, redeploying, or changing source code. Probes are read-only and non-blocking with under 1% overhead, and PII is redacted in-process before any data leaves the container's memory boundary (password, secret, token, authorization, cookie, key, signature, ssn and creditCard patterns are masked by default). Hyperprobe ships in-process SDKs for Node.js (@hyperprobe/node-sdk), Java (a bytecode-instrumentation agent), and Python (hyperprobe-agent), a VS Code extension, and an official Model Context Protocol (MCP) server (@hyperprobe/mcp-server) that lets AI assistants autonomously
  register conditional probes and read real runtime evidence instead of flat logs. The platform can run fully self-hosted via Docker Compose. Originally added to the API Evangelist network as a Y Combinator portfolio lead, this profile has been enriched from Hyperprobe's public developer surface.
image: https://hyperprobe.co/favicon.svg
layout: provider
mcp_servers:
- description: Official Hyperprobe MCP server, published to npm as @hyperprobe/mcp-server and run locally over stdio. It lets AI coding agents autonomously debug and trace running production code by dynamically regi
  name: Hyperprobe MCP Server
  slug: hyperprobe
modified: '2026-10-06'
name: Hyperprobe
nav: Providers
network: true
overview: 'Hyperprobe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Debugging, Developer Tools, and Runtime.


  Hyperprobe''s developer surface includes pricing, engineering blog, documentation, getting-started guide, signup flow, CLI, and 10 more developer resources.'
plans:
- name: Hyperprobe Plans Pricing
  plan_count: 4
  slug: hyperprobe-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 26.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperprobe/hyperprobe-2026-07-25T221912.png
security:
- kind: domain-security
  name: Hyperprobe Domain Security
  slug: hyperprobe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyperprobe
tags:
- Company
- Observability
- Debugging
- Developer Tools
- Runtime
- Artificial Intelligence
- MCP
- SDK
- Production Debugging
website: https://hyperprobe.co/
---
