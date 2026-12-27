---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Extraordinaire Agentic Access
  operation_count: 9
  slug: extraordinaire-ai-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) at work.extraordinaire.ai/mcp. A person signs in with OAuth 2.1 and PKCE and chooses the side and scopes; tools let an assistant start and follow requests, answer P
  name: Perla MCP Server
  slug: perla-mcp-server
- description: Public A2A agent (JSON-RPC message/send) that gives an estimated price and steps for a need and the link a person opens to send it, with no account and nothing saved.
  name: Perla A2A Agent
  slug: perla-a2a-agent
- baseURL: https://work.extraordinaire.ai/api/v1
  baseurl_source: declared
  description: The Files API from Extraordinaire, for files.
  name: Extraordinaire Files API
  slug: extraordinaire-ai-files-api
- baseURL: https://work.extraordinaire.ai/api/v1
  baseurl_source: declared
  description: The Requests API from Extraordinaire, for requests.
  name: Extraordinaire Requests API
  slug: extraordinaire-ai-requests-api
- baseURL: https://work.extraordinaire.ai/api/v1
  baseurl_source: declared
  description: The Sandbox API from Extraordinaire, for sandbox.
  name: Extraordinaire Sandbox API
  slug: extraordinaire-ai-sandbox-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/extraordinaire-ai/agentic-access/extraordinaire-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/extraordinaire-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/extraordinaire-ai/rate-limits/extraordinaire-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/extraordinaire-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/extraordinaire-ai/plans/extraordinaire-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extraordinaire-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/extraordinaire-ai/rules/extraordinaire-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/extraordinaire-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/extraordinaire-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/extraordinaire-ai/cli/extraordinaire-ai-cli.yml
  title: ''
  type: CLI
  url: cli/extraordinaire-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/extraordinaire-ai/conventions/extraordinaire-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/extraordinaire-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/extraordinaire-ai/conventions/extraordinaire-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/extraordinaire-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/extraordinaire-ai/sandbox/extraordinaire-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/extraordinaire-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/extraordinaire-ai/security/extraordinaire-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/extraordinaire-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/extraordinaire-ai/scopes/extraordinaire-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/extraordinaire-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://work.extraordinaire.ai/developers/versioning
- group: design
  href: https://artifacts.apis.io/extraordinaire-ai/lifecycle/extraordinaire-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/extraordinaire-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/extraordinaire-ai/errors/extraordinaire-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/extraordinaire-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/extraordinaire-ai/conformance/extraordinaire-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extraordinaire-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/extraordinaire-ai/llms/extraordinaire-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extraordinaire-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/extraordinaire-ai/a2a/extraordinaire-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/extraordinaire-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/extraordinaire-ai/mcp/extraordinaire-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/extraordinaire-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/extraordinaire-ai/mcp/extraordinaire-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/extraordinaire-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/extraordinaire-ai/well-known/extraordinaire-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/extraordinaire-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/extraordinaire-ai/well-known/extraordinaire-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extraordinaire-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/extraordinaire-ai/hosts/extraordinaire-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/extraordinaire-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/extraordinaire-ai/vendors/extraordinaire-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/extraordinaire-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/extraordinaire-ai/packages/extraordinaire-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/extraordinaire-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/extraordinaire-ai/packages/extraordinaire-ai-packages.yml
  title: ''
  type: Packages
  url: packages/extraordinaire-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/extraordinaire-ai/authentication/extraordinaire-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extraordinaire-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/extraordinaire-ai/security/extraordinaire-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/extraordinaire-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/extraordinaire-ai/security/extraordinaire-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extraordinaire-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extraordinaire.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://work.extraordinaire.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://work.extraordinaire.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://work.extraordinaire.ai/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://work.extraordinaire.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://work.extraordinaire.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://work.extraordinaire.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extraordinaire.ai/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extraordinaire.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: https://work.extraordinaire.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://extraordinaire.ai/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/extraordinaire-ai
- group: agent
  title: ''
  type: LLMsTxt
  url: https://work.extraordinaire.ai/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://extraordinaire.ai/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://work.extraordinaire.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://work.extraordinaire.ai/about
created: '2026-12-24'
description: Extraordinaire (Extraordinaire AI SRL, in formation, Brussels) is an AI studio and a network of independent experts. Its product Extraordinaire Work is run by Perla, an AI that turns a need into a priced plan, the right expert or tool, and a result a person can check; a person approves every plan, payment and result. Developers and AI assistants connect through a remote MCP server with OAuth 2.1, a REST API with self-serve personal keys and a keyless sandbox, and a public A2A agent that previews a request with no account.
image: https://extraordinaire.ai/social-en-20261223-cards-tahkwsjjoofdpnobkyfmoomdhksd.png
layout: provider
mcp_servers:
- description: Remote MCP server at work.extraordinaire.ai requiring OAuth; 44 tools listed.
  name: Perla MCP server
  slug: perla-mcp-server
modified: '2026-12-24'
name: Extraordinaire
nav: Providers
network: true
overview: 'Extraordinaire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Files API, Requests API, Sandbox API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Experts.


  The Extraordinaire catalog on APIs.io includes 1 Spectral governance ruleset.


  Extraordinaire''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 37 more developer resources.'
plans:
- name: Extraordinaire Plans Pricing
  plan_count: 19
  slug: extraordinaire-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Extraordinaire Rate Limits
  slug: extraordinaire-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Extraordinaire API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: extraordinaire-ai-rules
scopes:
- name: Extraordinaire Scopes
  scope_count: 6
  slug: extraordinaire-ai-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.37
      facet: regulatory
      mean: 15.1
      score: 50.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.81
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Extraordinaire Authentication
  slug: extraordinaire-ai-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Extraordinaire Domain Security
  slug: extraordinaire-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Extraordinaire Vulnerability Disclosure
  slug: extraordinaire-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: preview-a-request
  slug: extraordinaire-ai-preview-a-request
  url: https://artifacts.apis.io/extraordinaire-ai/skills/extraordinaire-ai-preview-a-request.md
- name: start-and-follow-a-request
  slug: extraordinaire-ai-start-and-follow-a-request
  url: https://artifacts.apis.io/extraordinaire-ai/skills/extraordinaire-ai-start-and-follow-a-request.md
slug: extraordinaire-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Experts
- Marketplace
- Professional Services
- A2A
website: https://extraordinaire.ai/
---
