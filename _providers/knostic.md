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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Knostic Agentic Access
  operation_count: 12
  slug: knostic-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://agentmesh.knostic.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: VS Code / IDE marketplace extensions with risk assessment
  name: Knostic Extensions API
  phrasing_intents:
  - id: listExtensions
    intent: Search VSCode extensions by risk
    question: Is this VSCode extension risky?
  - id: getExtension
    intent: Get an extension's risk details
    question: What risk level does a specific extension have?
  phrasing_ops: 2
  slug: knostic-extensions-api
- baseURL: https://agentmesh.knostic.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: Model Context Protocol servers discovered and scanned by AgentMesh
  name: Knostic MCP API
  phrasing_intents:
  - id: listMcp
    intent: Search MCP servers
    question: Which MCP servers are available for my agent to connect to?
  - id: getMcp
    intent: Get an MCP server's details
    question: What scan results and version history does a particular MCP server have?
  - id: getMcpVersionScans
    intent: Get scan results for an MCP version
    question: How do I inspect the historical scan results for one version of an MCP server?
  phrasing_ops: 3
  slug: knostic-mcp-api
- baseURL: https://agentmesh.knostic.ai/api
  baseurl_source: declared
  description: On-demand security scans and scan history (API key required)
  name: Knostic Scans API
  phrasing_intents:
  - id: scanSkill
    intent: Scan a skill for security issues
    question: How do I check a skill for security issues?
  - id: scanExtension
    intent: Scan an IDE extension for security issues
    question: How do I check a VS Code extension for security issues?
  - id: listScans
    intent: List my ad hoc security scans
    question: Which security scans have I run recently?
  - id: getScan
    intent: Get the result of a security scan
    question: Has my security scan finished yet?
  phrasing_ops: 4
  slug: knostic-scans-api
- baseURL: https://agentmesh.knostic.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: AI agent skills (SKILL.md) discovered and scanned by AgentMesh
  name: Knostic Skills API
  phrasing_intents:
  - id: listSkills
    intent: Search and list AI agent skills
    question: Which AI agent skills have been scanned for security?
  - id: getSkill
    intent: Get a skill's details and scan results
    question: What scan results does a specific skill version have?
  - id: getVersionScans
    intent: Get scan results for one skill version
    question: What did each scanner find in one version of a skill?
  phrasing_ops: 3
  slug: knostic-skills-api
artifact_total: 23
collections:
- collection_type: open
  name: Knostic AgentMesh extensions API
  slug: open-knostic-extensions-api
- collection_type: open
  name: Knostic AgentMesh extensions mcp API
  slug: open-knostic-mcp-api
- collection_type: open
  name: Knostic AgentMesh extensions scans API
  slug: open-knostic-scans-api
- collection_type: open
  name: Knostic AgentMesh extensions skills API
  slug: open-knostic-skills-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.knostic.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/knostic/plans/knostic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knostic-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.knostic.ai/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/knostic/capabilities/knostic-capability-edges.yml
  title: Knostic Business Capability Map
  type: CapabilityMap
  url: capabilities/knostic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/knostic/mcp/knostic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/knostic-mcp.yml
- group: other
  href: https://artifacts.apis.io/knostic/overlays/knostic-agentmesh-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/knostic-agentmesh-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/knostic/agentic-access/knostic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knostic-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.knostic.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentmesh.knostic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agentmesh.knostic.ai/api
- group: docs
  title: ''
  type: APIReference
  url: https://agentmesh.knostic.ai/api
- group: start
  title: ''
  type: Login
  url: https://agentmesh.knostic.ai/console
- group: operate
  title: ''
  type: Support
  url: https://www.knostic.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.knostic.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/knostic
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.knostic.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knostic.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.knostic.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://security.knostic.ai/
- group: auth
  href: https://artifacts.apis.io/knostic/security/knostic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/knostic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/knostic/security/knostic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knostic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/knostic/authentication/knostic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knostic-authentication.yml
- group: design
  href: https://artifacts.apis.io/knostic/conventions/knostic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knostic-conventions.yml
- group: design
  href: https://artifacts.apis.io/knostic/errors/knostic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knostic-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/knostic/rate-limits/knostic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knostic-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/knostic/conformance/knostic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knostic-conformance.yml
- group: design
  href: https://artifacts.apis.io/knostic/lifecycle/knostic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/knostic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/knostic/changelog/knostic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/knostic-changelog.yml
- group: design
  href: https://artifacts.apis.io/knostic/data-model/knostic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knostic-data-model.yml
- group: build
  href: https://artifacts.apis.io/knostic/packages/knostic-packages.yml
  title: ''
  type: Packages
  url: packages/knostic-packages.yml
- group: build
  href: https://artifacts.apis.io/knostic/cli/knostic-cli.yml
  title: ''
  type: CLI
  url: cli/knostic-cli.yml
- group: start
  href: https://artifacts.apis.io/knostic/sandbox/knostic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/knostic-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/knostic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/knostic/llms/knostic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knostic-llms.txt
- group: build
  href: https://artifacts.apis.io/knostic/examples/knostic-list-skills-response.json
  title: ''
  type: Examples
  url: examples/knostic-list-skills-response.json
- group: commercial
  href: https://artifacts.apis.io/knostic/terms/knostic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/knostic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/knostic/privacy/knostic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knostic-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/knostic/ai-preferences/knostic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/knostic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/knostic/data-license/knostic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/knostic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/knostic/extension-check-skill
created: '2026-07-17'
description: 'Knostic secures the AI agent supply chain inside the enterprise. Its platform discovers shadow AI, coding assistants, MCP servers and IDE extensions in use across an organization, then scans them for prompt injection, data exfiltration, secret and PII leakage, and destructive commands. Knostic runs AgentMesh, a public reputation and threat-intelligence service that continuously discovers, tracks and scans AI agent skills, Model Context Protocol servers, and VS Code / IDE marketplace extensions — roughly 80,500 skills, 4,800 MCP servers and 59,900 extensions as of July 2026 — and exposes that catalog with per-version scan verdicts through a REST API whose read endpoints answer anonymous callers. Knostic also ships a substantial open-source portfolio: AgentSonar (shadow-AI network detection), OpenAnt (LLM-based vulnerability discovery), MCP-Scanner, and security and telemetry plugins for OpenClaw agents.'
examples:
- key_count: 4
  name: Knostic List Extensions Response
  slug: knostic-list-extensions-response
- key_count: 4
  name: Knostic List Mcp Response
  slug: knostic-list-mcp-response
- key_count: 4
  name: Knostic List Skills Response
  slug: knostic-list-skills-response
finops:
- has_sources: true
  method: derived
  name: Knostic Finops
  primary_unit: user
  service_category: ''
  slug: knostic-finops
  template: false
image: https://www.knostic.ai/og-image.png
layout: provider
modified: '2026-10-06'
name: Knostic
nav: Providers
network: true
overview: 'Knostic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Extensions API, MCP API, Scans API, and 1 more. Tagged areas include Company, Security, Artificial Intelligence, AI Agents, and Agent Security.


  The Knostic catalog on APIs.io includes 1 Spectral governance ruleset.


  Knostic''s developer surface includes pricing, documentation, API reference, support, engineering blog, authentication, changelog, and 33 more developer resources.'
plans:
- name: Knostic Plans Pricing
  plan_count: 6
  slug: knostic-plans-pricing
- name: Knostic Price Estimates
  plan_count: 0
  slug: knostic-price-estimates
random_paper: 3
rate_limits:
- limit_count: 3
  name: Knostic Rate Limits
  slug: knostic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Knostic API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: knostic-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.46
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/knostic/knostic-2026-07-25T224003.png
security:
- kind: authentication
  name: Knostic Authentication
  slug: knostic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Knostic Domain Security
  slug: knostic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Knostic Trust Center
  slug: knostic-trust-center
  summary_line: SOC 2 Type 2
skill_count: 3
skills:
- name: knostic-audit-agent-supply-chain
  slug: knostic-audit-agent-supply-chain
  url: https://artifacts.apis.io/knostic/skills/knostic-audit-agent-supply-chain.md
- name: extension-check
  slug: knostic-extension-check
  url: https://artifacts.apis.io/knostic/skills/knostic-extension-check.md
- name: knostic-scan-on-demand
  slug: knostic-scan-on-demand
  url: https://artifacts.apis.io/knostic/skills/knostic-scan-on-demand.md
slug: knostic
tags:
- Company
- Security
- Artificial Intelligence
- AI Agents
- Agent Security
- Supply Chain Security
- MCP
- Threat Intelligence
- Developer Tools
- Shadow AI
website: https://www.knostic.ai/
---
