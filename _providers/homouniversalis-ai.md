---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 4
  name: Homo Universalis Agentic Access
  operation_count: 181
  slug: homouniversalis-ai-agentic-access
  summary_line: 181 operations · 88 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP servers: the zero-auth ephemeris and 7-Wisdoms server at /mcp, the zero-auth HU-DIAMOND read-only cryptographic and formal verifier at /mcp/diamond, the Wing III commerce se'
  name: Homo Universalis MCP Servers
  slug: homouniversalis-ai-mcp
- description: Agent2Agent JSON-RPC and HTTP+JSON endpoint for the Viveka agent, discoverable through the agent card served at /.well-known/agent-card.json; a Wing II variant is served at /mcp/diamond/a2a.
  name: Homo Universalis A2A Agent
  slug: homouniversalis-ai-a2a
- baseURL: https://homouniversalis.ai
  baseurl_source: declared
  description: The A2a API from Homo Universalis, for a2a.
  name: Homo Universalis A2a API
  slug: homouniversalis-ai-a2a-api
- baseURL: https://homouniversalis.ai
  baseurl_source: declared
  description: The Agora API from Homo Universalis, for agora.
  name: Homo Universalis Agora API
  slug: homouniversalis-ai-agora-api
- baseURL: https://homouniversalis.ai
  baseurl_source: declared
  description: The Mcp API from Homo Universalis, for mcp.
  name: Homo Universalis MCP API
  slug: homouniversalis-ai-mcp-api
- baseURL: https://homouniversalis.ai
  baseurl_source: declared
  description: The Sfumato API from Homo Universalis, for sfumato.
  name: Homo Universalis Sfumato API
  slug: homouniversalis-ai-sfumato-api
- baseURL: https://homouniversalis.ai
  baseurl_source: declared
  description: The .well Known API from Homo Universalis, for .well known.
  name: Homo Universalis .well Known API
  slug: homouniversalis-ai-well-known-api
- baseURL: https://homouniversalis.ai
  baseurl_source: declared
  description: The Wing III x402 Sovereign Bazaar API from Homo Universalis, for wing iii x402 sovereign bazaar.
  name: Homo Universalis Wing III x402 Sovereign Bazaar API
  slug: homouniversalis-ai-wing-iii-x402-sovereign-bazaar-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/homouniversalis-ai/agentic-access/homouniversalis-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/homouniversalis-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/homouniversalis-ai/rate-limits/homouniversalis-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/homouniversalis-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/homouniversalis-ai/plans/homouniversalis-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homouniversalis-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/homouniversalis-ai/rules/homouniversalis-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/homouniversalis-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/homouniversalis-ai/vocabulary/homouniversalis-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homouniversalis-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/homouniversalis-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/homouniversalis-ai/conventions/homouniversalis-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/homouniversalis-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/homouniversalis-ai/sandbox/homouniversalis-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/homouniversalis-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/homouniversalis-ai/scopes/homouniversalis-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/homouniversalis-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/homouniversalis-ai/lifecycle/homouniversalis-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/homouniversalis-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/homouniversalis-ai/errors/homouniversalis-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/homouniversalis-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/homouniversalis-ai/conformance/homouniversalis-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homouniversalis-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homouniversalis-ai/llms/homouniversalis-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homouniversalis-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/homouniversalis-ai/a2a/homouniversalis-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/homouniversalis-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/homouniversalis-ai/mcp/homouniversalis-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/homouniversalis-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/homouniversalis-ai/well-known/homouniversalis-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homouniversalis-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/homouniversalis-ai/well-known/homouniversalis-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homouniversalis-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/homouniversalis-ai/hosts/homouniversalis-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/homouniversalis-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://homouniversalis.ai/.well-known/security.txt
- group: docs
  title: ''
  type: APIReference
  url: https://homouniversalis.ai/docs
- group: auth
  href: https://artifacts.apis.io/homouniversalis-ai/authentication/homouniversalis-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/homouniversalis-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/homouniversalis-ai/security/homouniversalis-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homouniversalis-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homouniversalis-ai/security/homouniversalis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homouniversalis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homouniversalis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://homouniversalis.ai/fil-dor
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/David-Porto-Baraldes
- group: company
  title: ''
  type: Blog
  url: https://homouniversalis.ai/journal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homouniversalis.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homouniversalis.ai/legal
- group: commercial
  title: ''
  type: Pricing
  url: https://homouniversalis.ai/bazaar
- group: operate
  title: ''
  type: Support
  url: https://homouniversalis.ai/about
- group: other
  title: ''
  type: SBOM
  url: https://homouniversalis.ai/.well-known/sbom-robotics-edge.cdx.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://homouniversalis.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://homouniversalis.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://homouniversalis.ai/privacy
created: '2026-12-24'
description: 'Homo Universalis is an independent open-standards studio based in Barcelona (EU), maintained by David Porto Baraldés and Moisès Porto Baraldés, publishing its work under Apache-2.0. Its Viveka service at homouniversalis.ai exposes zero-auth REST endpoints, remote Streamable HTTP MCP servers and an A2A agent: Division A covers pure-stdlib software verification (EU Cyber Resilience Act CycloneDX/CSAF audits, post-quantum FIPS 204/205 signing, MCP supply-chain and tool-poisoning scans, macaroon/delegation-chain and A2A agent-card verification, multiparty barycenter checks, C2PA provenance notarization) sold per call over x402 v2 and the Machine Payments Protocol; Division B covers Swiss Ephemeris computational astronomy, etymology and comparative humanities, served free.'
image: https://homouniversalis.ai/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at homouniversalis.ai.
  name: Homo Universalis MCP servers
  slug: homo-universalis-mcp-servers
modified: '2026-12-24'
name: Homo Universalis
nav: Providers
network: true
overview: 'Homo Universalis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A2a API, Agora API, MCP API, and 5 more. Tagged areas include Company, MCP, A2A, Agents, and Verification.


  The Homo Universalis catalog on APIs.io includes 1 Spectral governance ruleset.


  Homo Universalis'' developer surface includes sandbox, API reference, authentication, documentation, engineering blog, pricing, support, and 28 more developer resources.'
plans:
- name: Homo Universalis Plans Pricing
  plan_count: 74
  slug: homouniversalis-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Homo Universalis Rate Limits
  slug: homouniversalis-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Homo Universalis API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 7
  slug: homouniversalis-ai-rules
scopes:
- name: Homo Universalis Scopes
  scope_count: 8
  slug: homouniversalis-ai-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.76
      facet: regulatory
      mean: 15.1
      score: 53.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.36
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Homo Universalis Authentication
  slug: homouniversalis-ai-authentication
  summary_line: apiKey/http/oauth2/none · 4 schemes
- kind: domain-security
  name: Homo Universalis Domain Security
  slug: homouniversalis-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Homo Universalis Vulnerability Disclosure
  slug: homouniversalis-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: homouniversalis-ai-agora-inscribe-and-withdraw
  slug: homouniversalis-ai-agora-inscribe-and-withdraw
  url: https://artifacts.apis.io/homouniversalis-ai/skills/homouniversalis-ai-agora-inscribe-and-withdraw.md
- name: homouniversalis-ai-audit-eu-cra-sbom
  slug: homouniversalis-ai-audit-eu-cra-sbom
  url: https://artifacts.apis.io/homouniversalis-ai/skills/homouniversalis-ai-audit-eu-cra-sbom.md
- name: homouniversalis-ai-compute-ephemeris-oracle
  slug: homouniversalis-ai-compute-ephemeris-oracle
  url: https://artifacts.apis.io/homouniversalis-ai/skills/homouniversalis-ai-compute-ephemeris-oracle.md
- name: homouniversalis-ai-scan-mcp-supply-chain
  slug: homouniversalis-ai-scan-mcp-supply-chain
  url: https://artifacts.apis.io/homouniversalis-ai/skills/homouniversalis-ai-scan-mcp-supply-chain.md
slug: homouniversalis-ai
tags:
- Company
- MCP
- A2A
- Agents
- Verification
- Post-Quantum Cryptography
- EU Cyber Resilience Act
- x402
- Astronomy
- Security
website: https://homouniversalis.ai/
---
