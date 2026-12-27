---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Local CLI (vantio run) plus Node and Python SDKs that record metadata for supported AI calls and MCP tool calls made by an agent process on the machine where it runs. Free, no account and no API key; '
  name: Vantio Optics CLI and SDKs
  slug: vantio-optics
- description: Read-only stdio MCP server (@vantio/optics-mcp) for Cursor and Claude Desktop that lists local Optics run logs, loads run metadata, exports proofs and discovers hosts. Observe only.
  name: Vantio Optics MCP Server
  slug: vantio-optics-mcp
- description: 'Stdio MCP server (@vantio/gate-mcp) listed in the official MCP registry as Vantio Gate: Policy Latch dry-run evaluation of would-be-blocked calls, policy normalization and, with an optional Pro API ke'
  name: Vantio Gate MCP Server
  slug: vantio-gate-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/vantio-ai/plans/vantio-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vantio-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/vantio-ai/cli/vantio-ai-cli.yml
  title: ''
  type: CLI
  url: cli/vantio-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/vantio-ai/security/vantio-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vantio-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vantio-ai/conformance/vantio-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vantio-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vantio-ai/llms/vantio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vantio-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vantio-ai/mcp/vantio-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vantio-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vantio-ai/well-known/vantio-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vantio-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/vantio-ai/well-known/vantio-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vantio-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vantio-ai/hosts/vantio-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vantio-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/vantio-ai/integrations/vantio-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vantio-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vantio-ai/vendors/vantio-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vantio-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/vantio-ai/packages/vantio-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/vantio-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/vantio-ai/packages/vantio-ai-packages.yml
  title: ''
  type: Packages
  url: packages/vantio-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/vantio-ai/security/vantio-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vantio-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vantio-ai/security/vantio-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vantio-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vantio-ai/security/vantio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vantio.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://vantio.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://vantio.ai/docs/install
- group: commercial
  title: ''
  type: Pricing
  url: https://vantio.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://vantio.ai/support
- group: operate
  title: ''
  type: Contact
  url: https://vantio.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vantio.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vantio.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vantioai
- group: company
  title: ''
  type: About
  url: https://vantio.ai/company
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vantio.ai/privacy
created: '2026-12-24'
description: Vantio (Vantio AI, Inc., a Delaware C corporation founded in Pittsburgh in 2026) builds AI runtime security for Linux. Vantio Optics is a free, local CLI with Node and Python SDKs that records metadata for every supported AI call an agent makes (provider, destination, method and path, status, bytes, duration) without storing prompts or completions, with OpenTelemetry export. Vantio publishes stdio MCP servers for Optics (read-only observe) and Gate (Policy Latch dry-run evaluate). Phantom Engine, in Early Access, applies kernel-level file-open deny on Ubuntu 24.04; Enterprise is planned custom scope. There is no public hosted HTTP API.
image: https://vantio.ai/opengraph-image
layout: provider
mcp_servers:
- description: Read-only Observe / Sight Loop for AI agents and IDEs; lists local run logs, inspects traffic metadata, exports proofs, discovers hosts. Cannot enforce policy.
  name: Vantio MCP servers
  slug: io-github-vantioai-vantio-optics
modified: '2026-12-24'
name: Vantio
nav: Providers
network: true
overview: 'Vantio is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, Runtime Security, Linux, and AI Agents.


  Vantio''s developer surface includes CLI, documentation, getting-started guide, pricing, support, and 22 more developer resources.'
plans:
- name: Vantio Plans Pricing
  plan_count: 3
  slug: vantio-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Vantio Rate Limits
  slug: vantio-ai-rate-limits
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    base: 31.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 78.3
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vantio Domain Security
  slug: vantio-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vantio Vulnerability Disclosure
  slug: vantio-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Vantio Trust Center
  slug: vantio-ai-trust-center
  summary_line: trust center published
slug: vantio-ai
tags:
- Company
- AI Security
- Runtime Security
- Linux
- AI Agents
- Observability
- MCP
- CLI
website: https://vantio.ai/
---
