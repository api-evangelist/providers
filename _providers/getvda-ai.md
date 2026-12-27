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
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Admission authority for the suite — an A2A agent (6 skills) that runs holder-binding (DID-auth), intake and gap analysis for a candidate agent and issues a Witness-sealed admission credential against '
  name: VDA Onboarding Agent
  slug: vda-onboarding-agent
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Agents API from Verified Digital Agents (VDA) — 2 operation(s) for agents.
  name: Verified Digital Agents (VDA) Agents API
  slug: getvda-ai-agents-api
- baseURL: https://acp.getvda.ai
  baseurl_source: contract
  description: The Bundles API from Verified Digital Agents (VDA) — 2 operation(s) for bundles.
  name: Verified Digital Agents (VDA) Bundles API
  slug: getvda-ai-bundles-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The C2MD Edge API from Verified Digital Agents (VDA) — 1 operation(s) for c2md edge.
  name: Verified Digital Agents (VDA) C2MD Edge API
  slug: getvda-ai-c2md-edge-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Copilot Studio.yaml API from Verified Digital Agents (VDA) — 1 operation(s) for copilot studio.yaml.
  name: Verified Digital Agents (VDA) Copilot Studio.yaml API
  slug: getvda-ai-copilot-studio-yaml-api
- baseURL: https://acp.getvda.ai
  baseurl_source: contract
  description: The Environments API from Verified Digital Agents (VDA) — 6 operation(s) for environments.
  name: Verified Digital Agents (VDA) Environments API
  slug: getvda-ai-environments-api
- baseURL: https://hitl.getvda.ai
  baseurl_source: contract
  description: The Genesis API from Verified Digital Agents (VDA) — 1 operation(s) for genesis.
  name: Verified Digital Agents (VDA) Genesis API
  slug: getvda-ai-genesis-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The GOSCE Portfolio API from Verified Digital Agents (VDA) — 2 operation(s) for gosce portfolio.
  name: Verified Digital Agents (VDA) GOSCE Portfolio API
  slug: getvda-ai-gosce-portfolio-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Governance.md API from Verified Digital Agents (VDA) — 1 operation(s) for governance.md.
  name: Verified Digital Agents (VDA) Governance.md API
  slug: getvda-ai-governance-md-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Health API from Verified Digital Agents (VDA) — 1 operation(s) for health.
  name: Verified Digital Agents (VDA) Health API
  slug: getvda-ai-health-api
- baseURL: https://acp.getvda.ai
  baseurl_source: contract
  description: The Healthz API from Verified Digital Agents (VDA) — 1 operation(s) for healthz.
  name: Verified Digital Agents (VDA) Healthz API
  slug: getvda-ai-healthz-api
- baseURL: https://hitl.getvda.ai
  baseurl_source: contract
  conformant_ops: 0
  description: The Livez API from Verified Digital Agents (VDA) — 1 operation(s) for livez.
  name: Verified Digital Agents (VDA) Livez API
  slug: getvda-ai-livez-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Llms.txt API from Verified Digital Agents (VDA) — 1 operation(s) for llms.txt.
  name: Verified Digital Agents (VDA) Llms.txt API
  slug: getvda-ai-llms-txt-api
- baseURL: https://hitl.getvda.ai
  baseurl_source: contract
  description: The Mcp API from Verified Digital Agents (VDA) — 1 operation(s) for mcp.
  name: Verified Digital Agents (VDA) MCP API
  slug: getvda-ai-mcp-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Mcp Free API from Verified Digital Agents (VDA) — 1 operation(s) for mcp free.
  name: Verified Digital Agents (VDA) Mcp Free API
  slug: getvda-ai-mcp-free-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Mcp Metered API from Verified Digital Agents (VDA) — 1 operation(s) for mcp metered.
  name: Verified Digital Agents (VDA) Mcp Metered API
  slug: getvda-ai-mcp-metered-api
- baseURL: https://hitl.getvda.ai
  baseurl_source: contract
  conformant_ops: 0
  description: The Openapi.json API from Verified Digital Agents (VDA) — 1 operation(s) for openapi.json.
  name: Verified Digital Agents (VDA) Openapi.json API
  slug: getvda-ai-openapi-json-api
- baseURL: https://acp.getvda.ai
  baseurl_source: contract
  conformant_ops: 0
  description: The Readyz API from Verified Digital Agents (VDA) — 1 operation(s) for readyz.
  name: Verified Digital Agents (VDA) Readyz API
  slug: getvda-ai-readyz-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Robots.txt API from Verified Digital Agents (VDA) — 1 operation(s) for robots.txt.
  name: Verified Digital Agents (VDA) Robots.txt API
  slug: getvda-ai-robots-txt-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Router API from Verified Digital Agents (VDA) — 1 operation(s) for router.
  name: Verified Digital Agents (VDA) Router API
  slug: getvda-ai-router-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Selftest API from Verified Digital Agents (VDA) — 1 operation(s) for selftest.
  name: Verified Digital Agents (VDA) Selftest API
  slug: getvda-ai-selftest-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Sitemap.xml API from Verified Digital Agents (VDA) — 1 operation(s) for sitemap.xml.
  name: Verified Digital Agents (VDA) Sitemap.xml API
  slug: getvda-ai-sitemap-xml-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Solutions API from Verified Digital Agents (VDA) — 3 operation(s) for solutions.
  name: Verified Digital Agents (VDA) Solutions API
  slug: getvda-ai-solutions-api
- baseURL: https://hitl.getvda.ai
  baseurl_source: contract
  description: The Tools API from Verified Digital Agents (VDA) — 10 operation(s) for tools.
  name: Verified Digital Agents (VDA) Tools API
  slug: getvda-ai-tools-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  description: The Verify API from Verified Digital Agents (VDA) — 1 operation(s) for verify.
  name: Verified Digital Agents (VDA) Verify API
  slug: getvda-ai-verify-api
- baseURL: https://acp.getvda.ai
  baseurl_source: contract
  conformant_ops: 0
  description: The .well Known API from Verified Digital Agents (VDA) — 6 operation(s) for .well known.
  name: Verified Digital Agents (VDA) .well Known API
  slug: getvda-ai-well-known-api
- baseURL: https://witness.getvda.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Witness API from Verified Digital Agents (VDA) — 23 operation(s) for witness.
  name: Verified Digital Agents (VDA) Witness API
  slug: getvda-ai-witness-api
artifact_total: 43
common:
- group: company
  title: ''
  type: Blog
  url: https://getvda.ai/blog/
- group: other
  href: https://artifacts.apis.io/getvda-ai/capabilities/getvda-ai-capability-edges.yml
  title: Verified Digital Agents (VDA) Business Capability Map
  type: CapabilityMap
  url: capabilities/getvda-ai-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://witness.getvda.ai/api/witness/mcp
- group: agent
  href: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-seal-and-verify-agent-action.md
  title: ''
  type: AgentSkill
  url: skills/getvda-ai-seal-and-verify-agent-action.md
- group: agent
  href: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-issue-check-revoke-admission-credential.md
  title: ''
  type: AgentSkill
  url: skills/getvda-ai-issue-check-revoke-admission-credential.md
- group: agent
  title: ''
  type: MCPServer
  url: https://hitl.getvda.ai/mcp
- group: agent
  href: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-raise-and-resolve-hitl-decision.md
  title: ''
  type: AgentSkill
  url: skills/getvda-ai-raise-and-resolve-hitl-decision.md
- group: agent
  href: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-govern-change-with-acp.md
  title: ''
  type: AgentSkill
  url: skills/getvda-ai-govern-change-with-acp.md
- group: agent
  title: ''
  type: MCPServer
  url: https://c2md.getvda.ai/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://router.getvda.ai/mcp
- group: company
  title: ''
  type: Website
  url: https://getvda.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://getvda.ai/governance-cycle.html
- group: start
  title: Get going (MCP / agent-first)
  type: GettingStarted
  url: https://witness.getvda.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getvda-ai
- group: operate
  title: hello@getvda.ai
  type: Contact
  url: mailto:hello@getvda.ai
- group: agent
  href: https://artifacts.apis.io/getvda-ai/llms/getvda-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getvda-ai-llms.txt
- group: agent
  title: Provider-hosted llms.txt
  type: LLMsTxt
  url: https://getvda.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/getvda-ai/a2a/getvda-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getvda-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getvda-ai/mcp/getvda-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getvda-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/getvda-ai/mcp/getvda-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getvda-ai-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/getvda-ai/packages/getvda-ai-packages.yml
  title: ''
  type: Packages
  url: packages/getvda-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/getvda-ai/packages/getvda-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/getvda-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/getvda-ai/well-known/getvda-ai-well-known.yml
  title: ''
  type: X-WellKnownProbe
  url: well-known/getvda-ai-well-known.yml
- group: design
  href: https://artifacts.apis.io/getvda-ai/conformance/getvda-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getvda-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/getvda-ai/errors/getvda-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getvda-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getvda-ai/lifecycle/getvda-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getvda-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/getvda-ai/scopes/getvda-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getvda-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/getvda-ai/authentication/getvda-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getvda-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getvda-ai/security/getvda-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvda-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/getvda-ai/conventions/getvda-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getvda-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/getvda-ai/conventions/getvda-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getvda-ai-conventions.yml
- group: other
  href: https://artifacts.apis.io/getvda-ai/regulatory/getvda-ai-regulatory-posture.yml
  title: ''
  type: X-RegulatoryPosture
  url: regulatory/getvda-ai-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/getvda-ai/regulatory/getvda-ai-regulatory-posture.yml
  title: ''
  type: DataResidency
  url: regulatory/getvda-ai-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/getvda-ai/regulatory/getvda-ai-regulatory-posture.yml
  title: ''
  type: AITransparency
  url: regulatory/getvda-ai-regulatory-posture.yml
- group: start
  href: https://artifacts.apis.io/getvda-ai/sandbox/getvda-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getvda-ai-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/getvda-ai/plans/getvda-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getvda-ai-plans-pricing.yml
- group: commercial
  title: Witness tiers (in the served agent card terms block)
  type: Pricing
  url: https://witness.getvda.ai/.well-known/agent-card.json
- group: operate
  href: https://artifacts.apis.io/getvda-ai/rate-limits/getvda-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getvda-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/getvda-ai/data-model/getvda-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getvda-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/getvda-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/getvda-ai/overlays/getvda-ai-witness-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getvda-ai-witness-overlay.yaml
- group: other
  title: ''
  type: X-Robots
  url: https://getvda.ai/robots.txt
- group: other
  title: ''
  type: X-Sitemap
  url: https://getvda.ai/sitemap.xml
- group: start
  title: ''
  type: X-Demo
  url: https://getvda.ai/demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getvda-ai/rssa
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getvda-ai/mcp-drift-guard
created: '2026-09-19'
description: 'Verified Digital Agents (VDA, getvda.ai) sells governance for AI agents that can be proved after the fact: Witness seals every governed decision into an Ed25519-signed, hash-chained record (anchored to Sigstore Rekor and RFC 3161 TSAs on the paid tier) and produces EU AI Act Article 12 evidence; C2MD turns EU AI Act, GDPR, NIST SP 800-53 and ISO 42001 controls into governance Markdown agents can follow; ACP versions, tests, approves and signs that governance in git and serves it as signed bundles; Onboarding admits agents and issues Witness-sealed admission credentials against did:web identities; HITL routes what exceeds an agent''s authority to a human and seals the decision. Every block publishes a signed A2A agent card, Witness/C2MD/HITL run remote MCP servers, and Witness/HITL/ACP publish OpenAPI 3.1. The same operator runs GOSCE, a 98-server fleet of templated, x402-metered MCP/A2A agents under *.getvda.ai — the "VDA / GOSCE" author that a2aregistry.org counted as 98 agents.'
finops:
- has_sources: true
  method: derived
  name: Verified Digital Agents (VDA) Finops
  primary_unit: seals
  service_category: ''
  slug: getvda-ai-finops
  template: false
image: https://getvda.ai/favicon.svg
layout: provider
mcp_servers:
- description: ''
  name: Verified Digital Agents (VDA) MCP Server
  slug: mcp
- description: ''
  name: Verified Digital Agents (VDA) MCP Server
  slug: mcp-2
- description: ''
  name: Verified Digital Agents (VDA) MCP Server
  slug: mcp-3
- description: ''
  name: Verified Digital Agents (VDA) MCP Server
  slug: mcp-4
modified: '2026-10-06'
name: Verified Digital Agents (VDA)
nav: Providers
network: true
overview: 'Verified Digital Agents (VDA) publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Agents API, Bundles API, C2MD Edge API, and 24 more. Tagged areas include Company, AI Agents, AI Governance, Compliance, and Audit Trail.


  The Verified Digital Agents (VDA) catalog on APIs.io includes 1 Spectral governance ruleset.


  Verified Digital Agents (VDA)''s developer surface includes engineering blog, documentation, getting-started guide, authentication, sandbox, pricing, and 40 more developer resources.'
plans:
- name: Verified Digital Agents (VDA) Plans Pricing
  plan_count: 2
  slug: getvda-ai-plans-pricing
- name: Verified Digital Agents (VDA) Price Estimates
  plan_count: 0
  slug: getvda-ai-price-estimates
random_paper: 2
rate_limits:
- limit_count: 7
  name: Verified Digital Agents (VDA) Rate Limits
  slug: getvda-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Verified Digital Agents (VDA) API Rules
  rule_count: 45
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 7
  slug: getvda-ai-rules
scopes:
- name: Verified Digital Agents (VDA) Scopes
  scope_count: 6
  slug: getvda-ai-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.34
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 46.5
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    conformance: first-party
    contracts:
      callable: 42.3
      derived: 0
      marker_coverage: 38.5
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getvda-ai/getvda-ai-2026-10-11T104901.png
security:
- kind: authentication
  name: Verified Digital Agents (VDA) Authentication
  slug: getvda-ai-authentication
  summary_line: http/oauth2/x402-payment · 7 schemes
- kind: domain-security
  name: Verified Digital Agents (VDA) Domain Security
  slug: getvda-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: getvda-ai-govern-change-with-acp
  slug: getvda-ai-govern-change-with-acp
  url: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-govern-change-with-acp.md
- name: getvda-ai-issue-check-revoke-admission-credential
  slug: getvda-ai-issue-check-revoke-admission-credential
  url: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-issue-check-revoke-admission-credential.md
- name: getvda-ai-raise-and-resolve-hitl-decision
  slug: getvda-ai-raise-and-resolve-hitl-decision
  url: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-raise-and-resolve-hitl-decision.md
- name: getvda-ai-seal-and-verify-agent-action
  slug: getvda-ai-seal-and-verify-agent-action
  url: https://artifacts.apis.io/getvda-ai/skills/getvda-ai-seal-and-verify-agent-action.md
slug: getvda-ai
tags:
- Company
- AI Agents
- AI Governance
- Compliance
- Audit Trail
- Agent Identity
- A2A
- MCP
- x402
- EU AI Act
- Human-in-the-loop
website: https://getvda.ai/
---
