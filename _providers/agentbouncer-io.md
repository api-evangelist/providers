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
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Control-plane HTTP API the official SDKs call to download the signed policy bundle, send batched verification telemetry, report DDoS blocks and submit agent reputation feedback. Requests are authentic
  name: AgentBouncer Control Plane API
  slug: agentbouncer-control-plane-api
- description: 'Remote streamable-http MCP server published by AgentBouncer to the official MCP Registry as io.agentbouncer/mcp: verify AI agents, enforce RFC 9421 and OAuth 2.1 policies, and issue portable passports'
  name: AgentBouncer MCP Server
  slug: agentbouncer-mcp-server
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/agentbouncer-io/llms/agentbouncer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentbouncer-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentbouncer-io/well-known/agentbouncer-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentbouncer-io-security.txt
- group: auth
  href: https://artifacts.apis.io/agentbouncer-io/well-known/agentbouncer-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentbouncer-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/agentbouncer-io/well-known/agentbouncer-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentbouncer-io-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agentbouncer-io/mcp/agentbouncer-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentbouncer-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentbouncer-io/security/agentbouncer-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentbouncer-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/agentbouncer-io/lifecycle/agentbouncer-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentbouncer-io-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/agentbouncer-io/hosts/agentbouncer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentbouncer-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentbouncer-io/integrations/agentbouncer-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentbouncer-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/agentbouncer-io/packages/agentbouncer-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentbouncer-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://agentbouncer.io/en/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@agentbouncer/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://agentbouncer.io/en/docs#quickstart
- group: auth
  href: https://artifacts.apis.io/agentbouncer-io/security/agentbouncer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentbouncer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentbouncer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agentbouncer.io/en/docs
- group: company
  title: ''
  type: Blog
  url: https://agentbouncer.io/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentbouncer/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentbouncer.io/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.agentbouncer.io/en/signup
- group: start
  title: ''
  type: Login
  url: https://app.agentbouncer.io/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentbouncer.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentbouncer.io/en/privacy
created: '2026-12-24'
description: AgentBouncer is a cryptographic identity, attestation and authorization layer for autonomous AI agents calling MCP servers, internal APIs and paid endpoints. Its TypeScript and Python SDKs sign outbound agent requests with RFC 9421 HTTP Message Signatures (web-bot-auth) and RFC 9530 Content-Digest, and verify inbound requests in-process against Ed25519-signed policy bundles synced from the AgentBouncer control plane, enforcing OAuth 2.1 step-up, Agent Passport JWTs, tool-level MCP policies and rate limits. It also publishes a remote MCP server in the official MCP Registry.
image: https://agentbouncer.io/images/og/home-en.png
layout: provider
mcp_servers:
- description: Verify AI agents, enforce RFC 9421 & OAuth 2.1 policies, and issue portable passports.
  name: AgentBouncer MCP server
  slug: agentbouncer-mcp-server
modified: '2026-12-24'
name: AgentBouncer
nav: Providers
network: true
overview: 'AgentBouncer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Authorization, and Identity.


  AgentBouncer''s developer surface includes getting-started guide, documentation, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AgentBouncer Domain Security
  slug: agentbouncer-io-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: AgentBouncer Vulnerability Disclosure
  slug: agentbouncer-io-vulnerability-disclosure
  summary_line: contact published
slug: agentbouncer-io
tags:
- Company
- AI Agents
- MCP
- Authorization
- Identity
- Security
- HTTP Message Signatures
- OAuth
website: https://agentbouncer.io/
---
