---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: PeerFoundry Agentic Access
  operation_count: 5
  slug: peerfoundry-ai-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- description: 'MCP server that stores agent coordination state: create inboxes with webhook and A2A URLs and poll or acknowledge their events, schedule and cancel durable timers, take and release lease locks with fe'
  name: HoldKit MCP Server
  slug: holdkit-mcp
- description: MCP server that returns typed fields such as title and heading from public pages that have an active extractor, runs batches of extract calls, and lists and explains its extractors; it honours robots.
  name: TypedPull MCP Server
  slug: typedpull-mcp
- baseURL: https://run.peerfoundry.ai
  baseurl_source: declared
  description: The Feedback API from PeerFoundry, for feedback.
  name: PeerFoundry Feedback API
  slug: peerfoundry-ai-feedback-api
- baseURL: https://run.peerfoundry.ai
  baseurl_source: declared
  description: The Keys API from PeerFoundry, for keys.
  name: PeerFoundry Keys API
  slug: peerfoundry-ai-keys-api
- baseURL: https://run.peerfoundry.ai
  baseurl_source: declared
  description: The Run API from PeerFoundry, for run.
  name: PeerFoundry Run API
  slug: peerfoundry-ai-run-api
- baseURL: https://run.peerfoundry.ai
  baseurl_source: declared
  description: The To Markdown API from PeerFoundry, for to markdown.
  name: PeerFoundry To Markdown API
  slug: peerfoundry-ai-to-markdown-api
- baseURL: https://run.peerfoundry.ai
  baseurl_source: declared
  description: The Transcribe API from PeerFoundry, for transcribe.
  name: PeerFoundry Transcribe API
  slug: peerfoundry-ai-transcribe-api
artifact_total: 20
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://run.peerfoundry.ai/mcp
- group: agent
  href: https://artifacts.apis.io/peerfoundry-ai/agentic-access/peerfoundry-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peerfoundry-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/peerfoundry-ai/rate-limits/peerfoundry-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peerfoundry-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peerfoundry-ai/plans/peerfoundry-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peerfoundry-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/rules/peerfoundry-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/peerfoundry-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/json-ld/peerfoundry-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peerfoundry-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/vocabulary/peerfoundry-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peerfoundry-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peerfoundry-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/data-model/peerfoundry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peerfoundry-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/conventions/peerfoundry-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peerfoundry-ai-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://peerfoundry.ai/status
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/lifecycle/peerfoundry-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peerfoundry-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/errors/peerfoundry-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/peerfoundry-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/errors/peerfoundry-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peerfoundry-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peerfoundry-ai/conformance/peerfoundry-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peerfoundry-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peerfoundry-ai/llms/peerfoundry-ai-typedpull-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peerfoundry-ai-typedpull-llms.txt
- group: agent
  href: https://artifacts.apis.io/peerfoundry-ai/llms/peerfoundry-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peerfoundry-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/peerfoundry-ai/llms/peerfoundry-ai-holdkit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peerfoundry-ai-holdkit-llms.txt
- group: other
  href: https://artifacts.apis.io/peerfoundry-ai/a2a/peerfoundry-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/peerfoundry-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/peerfoundry-ai/mcp/peerfoundry-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peerfoundry-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/peerfoundry-ai/well-known/peerfoundry-ai-run-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peerfoundry-ai-run-security.txt
- group: agent
  href: https://artifacts.apis.io/peerfoundry-ai/well-known/peerfoundry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peerfoundry-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/peerfoundry-ai/hosts/peerfoundry-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peerfoundry-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/peerfoundry-ai/vendors/peerfoundry-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peerfoundry-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/peerfoundry-ai/packages/peerfoundry-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/peerfoundry-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/peerfoundry-ai/packages/peerfoundry-ai-packages.yml
  title: ''
  type: Packages
  url: packages/peerfoundry-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/peerfoundry-ai/authentication/peerfoundry-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peerfoundry-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peerfoundry-ai/security/peerfoundry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peerfoundry-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peerfoundry.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://peerfoundry.ai/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://run.peerfoundry.ai/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peerfoundry.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peerfoundry.ai/privacy
- group: other
  title: ''
  type: X-AcceptableUsePolicy
  url: https://peerfoundry.ai/aup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peerfoundry-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/peerfoundry-ai/run-workspace
- group: other
  title: ''
  type: Subprocessors
  url: https://peerfoundry.ai/privacy
created: '2026-12-24'
description: PeerFoundry is an individually operated, UAE-governed maker of agent tools served from peerfoundry.ai. Its main product, PeerFoundry Run, is a free beta code sandbox for AI agents that runs Python 3 and JavaScript with no outbound network, keeps workspace files for seven days, and converts files to Markdown and audio to transcripts, over REST and MCP. It also runs HoldKit, an MCP server for agent coordination state (inboxes, durable timers, lease locks, idempotency keys and a small key-value store), and TypedPull, an MCP server that returns typed fields from public pages. This slug entered the catalog from the public MCP registry listing for HoldKit.
image: https://peerfoundry.ai/mark.svg
jsonld:
- class_count: 8
  name: Peerfoundry Ai Context
  property_count: 52
  slug: peerfoundry-ai-context
layout: provider
mcp_servers:
- description: ''
  name: PeerFoundry MCP Server
  slug: mcp
- description: ''
  name: MCP endpoint
  slug: mcp-endpoint
- description: ''
  name: MCP endpoint
  slug: mcp-endpoint-2
modified: '2026-12-24'
name: PeerFoundry
nav: Providers
network: true
overview: 'PeerFoundry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Feedback API, Keys API, Run API, and 4 more. Tagged areas include Company, AI Agents, Code Execution, Sandbox, and MCP.


  The PeerFoundry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PeerFoundry''s developer surface includes authentication, documentation, getting-started guide, and 34 more developer resources.'
plans:
- name: PeerFoundry Plans Pricing
  plan_count: 1
  slug: peerfoundry-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 20
  name: PeerFoundry Rate Limits
  slug: peerfoundry-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PeerFoundry API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: peerfoundry-ai-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.66
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PeerFoundry Authentication
  slug: peerfoundry-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PeerFoundry Domain Security
  slug: peerfoundry-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: convert-file-to-markdown
  slug: peerfoundry-ai-convert-file-to-markdown
  url: https://artifacts.apis.io/peerfoundry-ai/skills/peerfoundry-ai-convert-file-to-markdown.md
- name: run-python-in-workspace
  slug: peerfoundry-ai-run-python-in-workspace
  url: https://artifacts.apis.io/peerfoundry-ai/skills/peerfoundry-ai-run-python-in-workspace.md
- name: transcribe-audio
  slug: peerfoundry-ai-transcribe-audio
  url: https://artifacts.apis.io/peerfoundry-ai/skills/peerfoundry-ai-transcribe-audio.md
slug: peerfoundry-ai
tags:
- Company
- AI Agents
- Code Execution
- Sandbox
- MCP
- Agent Coordination
- Idempotency
- Document Conversion
- Speech-to-Text
website: https://peerfoundry.ai/
---
