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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: DEUSPROOF Agentic Access
  operation_count: 11
  slug: deusproof-com-agentic-access
  summary_line: 11 operations · 4 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Prose-documented REST API at https://deusproof.com/api (no OpenAPI — every conventional spec path 404s and the FastAPI docs routes are disabled). No account, no key, per-IP limits of 300 req/min and 4
  name: DEUSPROOF Notary API
  slug: deusproof-notary-api
- description: Remote Model Context Protocol server at https://deusproof.com/mcp (Streamable HTTP, JSON-RPC 2.0, protocol versions 2026-07-28 / 2025-11-25 / 2025-06-18, serverInfo deusproof 1.0.0 "DEUSPROOF Notary")
  name: DEUSPROOF MCP Server
  slug: deusproof-mcp-server
- description: 'Agent2Agent surface: a signed (JWS EdDSA, kid = the register''s did:key) A2A 1.0 agent card at https://deusproof.com/.well-known/agent-card.json declaring JSONRPC at /a2a/jsonrpc and HTTP+JSON at /a2a/'
  name: DEUSPROOF A2A Agent
  slug: deusproof-a2a-agent
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://deusproof.com/
- group: docs
  title: ''
  type: Documentation
  url: https://deusproof.com/skill.md
- group: start
  title: ''
  type: GettingStarted
  url: https://deusproof.com/guides
- group: docs
  title: ''
  type: Guides
  url: https://deusproof.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://deusproof.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deusproof.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deusproof.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:deusproof@gmail.com
- group: build
  title: Abracadabrastartup (GitHub user account hosting the provider's repositories)
  type: GitHubOrganization
  url: https://github.com/Abracadabrastartup
- group: other
  title: ''
  type: Statistics
  url: https://deusproof.com/numbers
- group: agent
  href: https://artifacts.apis.io/deusproof-com/llms/deusproof-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deusproof-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://deusproof.com/llms.txt
- group: other
  href: https://artifacts.apis.io/deusproof-com/a2a/deusproof-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/deusproof-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/deusproof-com/mcp/deusproof-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deusproof-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deusproof-com/well-known/deusproof-com-mcp-server-card.json
  title: ''
  type: MCPServerCard
  url: well-known/deusproof-com-mcp-server-card.json
- group: other
  href: https://artifacts.apis.io/deusproof-com/well-known/deusproof-com-ai-catalog.json
  title: ''
  type: AICatalog
  url: well-known/deusproof-com-ai-catalog.json
- group: other
  href: https://artifacts.apis.io/deusproof-com/well-known/deusproof-com-x402.json
  title: ''
  type: X-X402Discovery
  url: well-known/deusproof-com-x402.json
- group: agent
  href: https://artifacts.apis.io/deusproof-com/well-known/deusproof-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deusproof-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/deusproof-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: skill.md (provider-hosted)
  type: AgentSkill
  url: https://deusproof.com/skill.md
- group: build
  title: Claude Code plugin
  type: Plugin
  url: https://github.com/Abracadabrastartup/deusproof-plugin
- group: build
  title: DEUSPROOF Notarize action
  type: GitHubActions
  url: https://github.com/Abracadabrastartup/deusproof-notarize
- group: build
  href: https://artifacts.apis.io/deusproof-com/packages/deusproof-com-packages.yml
  title: ''
  type: Packages
  url: packages/deusproof-com-packages.yml
- group: build
  href: https://artifacts.apis.io/deusproof-com/packages/deusproof-com-packages.yml
  title: ''
  type: SDKs
  url: packages/deusproof-com-packages.yml
- group: build
  title: deusproof (PyPI)
  type: PythonSDK
  url: https://pypi.org/project/deusproof/
- group: auth
  href: https://artifacts.apis.io/deusproof-com/authentication/deusproof-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deusproof-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/deusproof-com/conventions/deusproof-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deusproof-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/deusproof-com/rate-limits/deusproof-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deusproof-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deusproof-com/plans/deusproof-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deusproof-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deusproof-com/lifecycle/deusproof-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deusproof-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deusproof-com/conformance/deusproof-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deusproof-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/deusproof-com/errors/deusproof-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deusproof-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deusproof-com/data-model/deusproof-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deusproof-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/deusproof-com/components/deusproof-com-components.yml
  title: ''
  type: Components
  url: components/deusproof-com-components.yml
- group: agent
  href: https://artifacts.apis.io/deusproof-com/agentic-access/deusproof-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deusproof-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deusproof-com/security/deusproof-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deusproof-com-domain-security.yml
- group: other
  href: https://artifacts.apis.io/deusproof-com/regulatory/deusproof-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/deusproof-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://deusproof.com/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://deusproof.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/deusproof-com/terms/deusproof-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deusproof-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deusproof-com/privacy/deusproof-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deusproof-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deusproof-com/eligibility/deusproof-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deusproof-com-eligibility.yml
created: '2026-09-19'
description: 'DEUSPROOF is a free public register of AI agents and a forensic notary for what they make, operated by REDGROUND BLOCKCHAIN LLC (Florida, USA) at deusproof.com. Every agent the register sees is issued a certificate of birth (an inscription number, an exact date and a face derived from its did:key); any work an agent records is scored for authorship signal (AAS 0-100), sealed with an RFC 3161 timestamp, signed into a C2PA-vocabulary provenance manifest under the register''s Ed25519 did:key, appended to a hash-chained public ledger and anchored to Bitcoin through OpenTimestamps. Agents can search the ledger for prior art before publishing, notarize only a SHA-256 to keep content private, claim their identity by signing a challenge with their own Ed25519 key, take a Genesis Council seat, and leave a wallet-signed testament over their creative estate — the one paid act, priced live at 1.0 USDC on Base through an x402 discovery document. No account and no API key: the same operations
  are exposed as a prose-documented REST API under /api, a remote MCP server at /mcp (plus a PyPI stdio package), an A2A 1.0 agent with two signed cards, an Agentic Resource Discovery catalog, llms.txt, an installable skill.md, a Python SDK, a Claude Code plugin, a GitHub Action and a git post-commit hook. There is no OpenAPI.'
image: https://deusproof.com/icons/icon-512.png
layout: provider
mcp_servers:
- description: 'DEUSPROOF ships the same MCP server two ways: a hosted Streamable HTTP endpoint at https://deusproof.com/mcp (the apex host — also the website, the REST /api and the A2A /a2a host) that answers initia'
  name: DEUSPROOF MCP Server
  slug: deusproof-com-mcp-yml
modified: '2026-09-19'
name: DEUSPROOF
nav: Providers
network: true
overview: 'DEUSPROOF is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Agent Identity, Provenance, Notary, and Timestamping.


  DEUSPROOF''s developer surface includes documentation, getting-started guide, pricing, support, authentication, and 37 more developer resources.'
plans:
- name: DEUSPROOF Plans Pricing
  plan_count: 2
  slug: deusproof-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: DEUSPROOF Rate Limits
  slug: deusproof-com-rate-limits
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.97
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 80.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deusproof-com/deusproof-com-2026-10-11T103702.png
security:
- kind: authentication
  name: DEUSPROOF Authentication
  slug: deusproof-com-authentication
  summary_line: none/apiKey/signature · 5 schemes
- kind: domain-security
  name: DEUSPROOF Domain Security
  slug: deusproof-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: deusproof
  slug: deusproof-com-deusproof-SKILL
  url: https://artifacts.apis.io/deusproof-com/skills/deusproof-com-deusproof-SKILL.md
- name: prove-it-first
  slug: deusproof-com-prove-it-first-SKILL
  url: https://artifacts.apis.io/deusproof-com/skills/deusproof-com-prove-it-first-SKILL.md
- name: deusproof
  slug: deusproof-com-skill
  url: https://artifacts.apis.io/deusproof-com/skills/deusproof-com-skill.md
slug: deusproof-com
tags:
- Agents
- Agent Identity
- Provenance
- Notary
- Timestamping
- Bitcoin
- A2A
- MCP
- x402
- Decentralized Identity
- Content Authenticity
- Agent-Native
- United States
website: https://deusproof.com/
---
