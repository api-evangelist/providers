---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: brawsr Agentic Access
  operation_count: 16
  slug: brawsr-io-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.brawsr.io
  baseurl_source: declared
  description: The Checkpoints API from brawsr, for checkpoints.
  name: brawsr Checkpoints API
  slug: brawsr-io-checkpoints-api
- baseURL: https://api.brawsr.io
  baseurl_source: declared
  description: The Operations API from brawsr, for operations.
  name: brawsr Operations API
  slug: brawsr-io-operations-api
- baseURL: https://api.brawsr.io
  baseurl_source: declared
  description: The Sessions API from brawsr, for sessions.
  name: brawsr Sessions API
  slug: brawsr-io-sessions-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/brawsr-io/agentic-access/brawsr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brawsr-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/brawsr-io/rate-limits/brawsr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brawsr-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/rules/brawsr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/brawsr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/json-ld/brawsr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brawsr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/brawsr-io/vocabulary/brawsr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brawsr-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/brawsr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/data-model/brawsr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brawsr-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/conventions/brawsr-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/brawsr-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/conventions/brawsr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brawsr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/brawsr-io/security/brawsr-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/brawsr-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brawsr-io/security/brawsr-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brawsr-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/lifecycle/brawsr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brawsr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/errors/brawsr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brawsr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brawsr-io/conformance/brawsr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brawsr-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/brawsr-io/mcp/brawsr-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/brawsr-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/brawsr-io/mcp/brawsr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brawsr-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/brawsr-io/hosts/brawsr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brawsr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brawsr-io/integrations/brawsr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brawsr-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/brawsr-io/packages/brawsr-io-packages.yml
  title: ''
  type: SDKs
  url: packages/brawsr-io-packages.yml
- group: build
  href: https://artifacts.apis.io/brawsr-io/packages/brawsr-io-packages.yml
  title: ''
  type: Packages
  url: packages/brawsr-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/brawsr-io/authentication/brawsr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brawsr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brawsr-io/security/brawsr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brawsr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brawsr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.brawsr.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brawsr
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/brawsr/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.brawsr.io/docs/get-started/quickstart
created: '2026-12-24'
description: brawsr is a browser-as-a-service for automation that needs a deliberate recovery model. Its REST API creates authenticated cloud browser sessions that clients drive over the Chrome DevTools Protocol (Playwright, Puppeteer, Stagehand, raw CDP), captures checkpoints at caller-chosen safe points, and rewinds or forks a session from a checkpoint, with session lineage, activity and durable long-running operations. It ships TypeScript and Python SDKs and a local stdio MCP server for coding agents. Rewind restores browser-side state only; it does not undo effects a remote server already accepted.
json_schemas:
- name: Checkpoint
  property_count: 11
  slug: brawsr-io-checkpoint
- name: ForkRequest
  property_count: 4
  slug: brawsr-io-fork-request
- name: ForkResult
  property_count: 5
  slug: brawsr-io-fork-result
- name: Operation
  property_count: 12
  slug: brawsr-io-operation
- name: RewindResult
  property_count: 5
  slug: brawsr-io-rewind-result
- name: SessionDetail
  property_count: 18
  slug: brawsr-io-session-detail
jsonld:
- class_count: 30
  name: Brawsr Io Context
  property_count: 61
  slug: brawsr-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 17 tools listed.
  name: brawsr MCP server
  slug: brawsr-mcp-server
modified: '2026-12-24'
name: brawsr
nav: Providers
network: true
overview: 'brawsr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Checkpoints API, Operations API, and Sessions API. Tagged areas include Company, Browser Automation, Browser-as-a-Service, Chrome DevTools Protocol, and AI Agents.


  The brawsr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  brawsr''s developer surface includes authentication, documentation, getting-started guide, and 24 more developer resources.'
plans:
- name: brawsr Plans Pricing
  plan_count: 0
  slug: brawsr-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: brawsr Rate Limits
  slug: brawsr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: brawsr API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: brawsr-io-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.04
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 41.3
    discoverability: 61.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: brawsr Authentication
  slug: brawsr-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: brawsr Domain Security
  slug: brawsr-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: brawsr Vulnerability Disclosure
  slug: brawsr-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: brawsr-checkpoint-and-rewind
  slug: brawsr-io-checkpoint-and-rewind
  url: https://artifacts.apis.io/brawsr-io/skills/brawsr-io-checkpoint-and-rewind.md
- name: brawsr-fork-and-select
  slug: brawsr-io-fork-and-select
  url: https://artifacts.apis.io/brawsr-io/skills/brawsr-io-fork-and-select.md
- name: brawsr-inspect-session-workspace
  slug: brawsr-io-inspect-session-workspace
  url: https://artifacts.apis.io/brawsr-io/skills/brawsr-io-inspect-session-workspace.md
slug: brawsr-io
tags:
- Company
- Browser Automation
- Browser-as-a-Service
- Chrome DevTools Protocol
- AI Agents
- MCP
- Checkpoints
website: https://brawsr.io/
---
