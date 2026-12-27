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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for the Atlaso Plugin, providing shared memory for AI tools.
  name: Atlaso Plugin API
  slug: atlaso-plugin-api
- baseURL: https://atlaso.ai
  baseurl_source: declared
  description: 'Atlaso Labs Inc. API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: Atlaso Labs Inc. API
  slug: atlaso-ai-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/atlaso-ai/rules/atlaso-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/atlaso-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/atlaso-ai/vocabulary/atlaso-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atlaso-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/atlaso-ai/conformance/atlaso-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atlaso-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/atlaso-ai/llms/atlaso-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlaso-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/atlaso-ai/a2a/atlaso-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atlaso-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/atlaso-ai/mcp/atlaso-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atlaso-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atlaso-ai/well-known/atlaso-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlaso-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlaso-ai/hosts/atlaso-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlaso-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlaso-ai/vendors/atlaso-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlaso-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atlaso.ai/pricing
- group: auth
  href: https://artifacts.apis.io/atlaso-ai/security/atlaso-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlaso-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlaso.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atlaso.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.atlaso.ai/install.md
- group: operate
  title: ''
  type: Support
  url: https://docs.atlaso.ai/help/troubleshooting.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atlaso.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlaso.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atlaso-labs
- group: commercial
  href: https://artifacts.apis.io/atlaso-ai/terms/atlaso-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlaso-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlaso-ai/privacy/atlaso-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlaso-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlaso-ai/eligibility/atlaso-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlaso-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlaso-ai/ai-preferences/atlaso-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlaso-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlaso-ai/data-license/atlaso-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlaso-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlaso-labs/cursor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlaso-labs/codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlaso-labs/claude-code
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlaso-labs/antigravity
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.atlaso.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.atlaso.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-02'
  detail: The provider's documentation is public but does not expose a machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract; the MCP endpoint returns 406 Not Acceptable.
  evidence:
  - status: 406
    url: https://docs.atlaso.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: 'Atlaso Labs builds Atlaso, the AI memory layer: one memory for every AI tool and app you use. Its two products share that memory. The Atlaso Plugin brings it into Claude Code, Codex, Cursor, Claude Desktop, OpenCode, Antigravity and Grok Build today, capturing decisions and preferences as you work and recalling them in every connected tool. Atlaso Gateway, coming soon, adds the same memory to every call your own app, Claude Code or Codex makes to a model.'
image: https://www.atlaso.ai/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atlaso.ai requiring OAuth.
  name: Atlaso Labs Inc. MCP Server
  slug: atlaso-ai-mcp-yml
modified: '2026-11-01'
name: Atlaso Labs Inc.
nav: Providers
network: true
overview: 'Atlaso Labs Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Integration, Platform, and Tools.


  The Atlaso Labs Inc. catalog on APIs.io includes 1 Spectral governance ruleset.


  Atlaso Labs Inc.''s developer surface includes pricing, documentation, getting-started guide, support, and 25 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Atlaso Labs Inc. API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: atlaso-ai-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 28.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.93
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlaso-ai/atlaso-ai-2026-12-08T193152.png
security:
- kind: domain-security
  name: Atlaso Labs Inc. Domain Security
  slug: atlaso-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlaso-ai
tags:
- Artificial Intelligence
- Memory
- Integration
- Platform
- Tools
website: https://atlaso.ai/
---
