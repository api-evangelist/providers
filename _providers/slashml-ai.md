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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 13
  name: SlashML (/ ml) Agentic Access
  operation_count: 49
  slug: slashml-ai-agentic-access
  summary_line: 49 operations · 32 acting · 13 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Batch Operations API from SlashML (/ ml), for batch operations.
  name: SlashML (/ ml) Batch Operations API
  slug: slashml-ai-batch-operations-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Consolidation API from SlashML (/ ml), for consolidation.
  name: SlashML (/ ml) Consolidation API
  slug: slashml-ai-consolidation-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Embodied Robotics API from SlashML (/ ml), for embodied robotics.
  name: SlashML (/ ml) Embodied Robotics API
  slug: slashml-ai-embodied-robotics-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Health API from SlashML (/ ml), for health.
  name: SlashML (/ ml) Health API
  slug: slashml-ai-health-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Mem0-Compatible Memories API from SlashML (/ ml), for mem0-compatible memories.
  name: SlashML (/ ml) Mem0-Compatible Memories API
  slug: slashml-ai-mem0-compatible-memories-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The / ml Native Engine API from SlashML (/ ml), for / ml native engine.
  name: SlashML (/ ml) / ml Native Engine API
  slug: slashml-ai-ml-native-engine-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Platform Control Plane API from SlashML (/ ml), for platform control plane.
  name: SlashML (/ ml) Platform Control Plane API
  slug: slashml-ai-platform-control-plane-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Redaction & Per-Agent Access Control API from SlashML (/ ml), for redaction & per-agent access control.
  name: SlashML (/ ml) Redaction & Per-Agent Access Control API
  slug: slashml-ai-redaction-per-agent-access-control-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Stateful Decisions API from SlashML (/ ml), for stateful decisions.
  name: SlashML (/ ml) Stateful Decisions API
  slug: slashml-ai-stateful-decisions-api
- baseURL: https://api.slashml.ai
  baseurl_source: declared
  description: The Swarm Memory & Guardrails API from SlashML (/ ml), for swarm memory & guardrails.
  name: SlashML (/ ml) Swarm Memory & Guardrails API
  slug: slashml-ai-swarm-memory-guardrails-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/slashml-ai/agentic-access/slashml-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slashml-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/slashml-ai/rate-limits/slashml-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slashml-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slashml-ai/plans/slashml-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slashml-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slashml-ai/rules/slashml-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/slashml-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/slashml-ai/json-ld/slashml-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slashml-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/slashml-ai/vocabulary/slashml-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slashml-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slashml-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/slashml-ai/cli/slashml-ai-cli.yml
  title: ''
  type: CLI
  url: cli/slashml-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/slashml-ai/conventions/slashml-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slashml-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://slashml.ai/security
- group: auth
  href: https://artifacts.apis.io/slashml-ai/security/slashml-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/slashml-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/slashml-ai/lifecycle/slashml-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slashml-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slashml-ai/errors/slashml-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/slashml-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/slashml-ai/errors/slashml-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slashml-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slashml-ai/conformance/slashml-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slashml-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/slashml-ai/overlays/slashml-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slashml-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/slashml-ai/llms/slashml-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slashml-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/slashml-ai/mcp/slashml-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/slashml-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/slashml-ai/mcp/slashml-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slashml-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slashml-ai/well-known/slashml-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slashml-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/slashml-ai/hosts/slashml-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slashml-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/slashml-ai/integrations/slashml-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/slashml-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/slashml-ai/vendors/slashml-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slashml-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/slashml-ai/packages/slashml-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/slashml-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/slashml-ai/packages/slashml-ai-packages.yml
  title: ''
  type: Packages
  url: packages/slashml-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.slashml.ai&
- group: auth
  href: https://artifacts.apis.io/slashml-ai/authentication/slashml-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slashml-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slashml-ai/security/slashml-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/slashml-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/slashml-ai/security/slashml-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slashml-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slashml-ai/security/slashml-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashml-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slashml.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.slashml.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.slashml.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.slashml.ai/getting-started/quickstart/
- group: start
  title: ''
  type: SignUp
  url: https://app.slashml.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://slashml.ai/#pricing
- group: operate
  title: ''
  type: Support
  url: https://slashml.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slashml.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slashml-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slashml.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slashml.ai/privacy.html
created: '2026-12-24'
description: / ml (SlashML) is a self-improving context engine and persistent memory API for AI agents. It learns from every agent run, catches bad tool calls before they execute, prunes stale rules automatically, redacts PII and secrets inline, and provides code search and localization for coding agents. It is offered as a managed cloud API, as remote MCP servers (ml-memory and slashml-robotics), and as Python and npm SDKs, with private VPC deployment available for enterprises.
image: https://slashml.ai/og-card.png?v=6
json_schemas:
- name: AccessMode
  property_count: 0
  slug: slashml-ai-access-mode
- name: AuthorityTier
  property_count: 0
  slug: slashml-ai-authority-tier
- name: RedactPolicy
  property_count: 0
  slug: slashml-ai-redact-policy
- name: RedactScope
  property_count: 0
  slug: slashml-ai-redact-scope
jsonld:
- class_count: 4
  name: Slashml Ai Context
  property_count: 0
  slug: slashml-ai-context
layout: provider
mcp_servers:
- description: SlashML publishes two remote Streamable HTTP MCP servers (ml-memory and slashml-robotics), both registered in the Official MCP Registry, plus a local stdio package (@slashml/memory) for ml-memory.
  name: / ml (SlashML) MCP servers
  slug: ml-slashml-mcp-servers
modified: '2026-12-24'
name: SlashML (/ ml)
nav: Providers
network: true
overview: 'SlashML (/ ml) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Batch Operations API, Consolidation API, Embodied Robotics API, and 7 more. Tagged areas include Company, AI Agents, Agent Memory, Context Engineering, and MCP.


  The SlashML (/ ml) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SlashML (/ ml)''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 34 more developer resources.'
plans:
- name: SlashML (/ ml) Plans Pricing
  plan_count: 4
  slug: slashml-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: SlashML (/ ml) Rate Limits
  slug: slashml-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: SlashML (/ ml) API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 6
  slug: slashml-ai-rules
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 65.7
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SlashML (/ ml) Authentication
  slug: slashml-ai-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: SlashML (/ ml) Domain Security
  slug: slashml-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SlashML (/ ml) Vulnerability Disclosure
  slug: slashml-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: SlashML (/ ml) Trust Center
  slug: slashml-ai-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: slashml-ai-memory-recall
  slug: slashml-ai-memory-recall
  url: https://artifacts.apis.io/slashml-ai/skills/slashml-ai-memory-recall.md
- name: slashml-ai-redact-and-purge
  slug: slashml-ai-redact-and-purge
  url: https://artifacts.apis.io/slashml-ai/skills/slashml-ai-redact-and-purge.md
- name: slashml-ai-swarm-memory
  slug: slashml-ai-swarm-memory
  url: https://artifacts.apis.io/slashml-ai/skills/slashml-ai-swarm-memory.md
slug: slashml-ai
tags:
- Company
- AI Agents
- Agent Memory
- Context Engineering
- MCP
- Redaction
- Code Search
- Developer Tools
website: https://slashml.ai/
---
