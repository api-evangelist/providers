---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.area2-ai.com
  baseurl_source: declared
  description: 'The Area2 A2 Auth and A2 Perception Gateway (Relay) APIs: exchange client credentials for a DevJWT at auth.area2-ai.com, submit A2 Collector capture payloads to receive Perceptive Snapshot results (in'
  name: Area2 Perception Gateway API
  slug: area2-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/area2/rate-limits/area2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/area2-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/area2/rules/area2-rules.yml
  title: ''
  type: Spectral
  url: rules/area2-rules.yml
- group: design
  href: https://artifacts.apis.io/area2/json-ld/area2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/area2-context.jsonld
- group: design
  href: https://artifacts.apis.io/area2/vocabulary/area2-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/area2-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/area2/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/area2/data-model/area2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/area2-data-model.yml
- group: design
  href: https://artifacts.apis.io/area2/components/area2-components.yml
  title: ''
  type: Components
  url: components/area2-components.yml
- group: build
  href: https://artifacts.apis.io/area2/cli/area2-cli.yml
  title: ''
  type: CLI
  url: cli/area2-cli.yml
- group: operate
  href: https://artifacts.apis.io/area2/changelog/area2-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/area2-changelog.yml
- group: design
  href: https://artifacts.apis.io/area2/conventions/area2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/area2-conventions.yml
- group: start
  href: https://artifacts.apis.io/area2/sandbox/area2-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/area2-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/area2/authentication/area2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/area2-authentication.yml
- group: auth
  href: https://artifacts.apis.io/area2/scopes/area2-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/area2-scopes.yml
- group: operate
  href: https://artifacts.apis.io/area2/lifecycle/area2-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/area2-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.area2-ai.com/status/monitor
- group: design
  href: https://artifacts.apis.io/area2/lifecycle/area2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/area2-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/area2/errors/area2-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/area2-error-codes.yml
- group: design
  href: https://artifacts.apis.io/area2/conformance/area2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/area2-conformance.yml
- group: other
  href: https://artifacts.apis.io/area2/overlays/area2-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/area2-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/area2/mcp/area2-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/area2-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/area2/mcp/area2-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/area2-mcp.yml
- group: other
  href: https://artifacts.apis.io/area2/hosts/area2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/area2-hosts.yml
- group: build
  href: https://artifacts.apis.io/area2/integrations/area2-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/area2-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/area2/vendors/area2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/area2-vendors.yml
- group: build
  href: https://artifacts.apis.io/area2/packages/area2-packages.yml
  title: ''
  type: SDKs
  url: packages/area2-packages.yml
- group: build
  href: https://artifacts.apis.io/area2/packages/area2-packages.yml
  title: ''
  type: Packages
  url: packages/area2-packages.yml
- group: auth
  href: https://artifacts.apis.io/area2/security/area2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/area2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://area2.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.area2.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.area2.ai/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.area2.ai/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.area2.ai/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://area2.ai/#/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://area2.ai/#/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://area2.ai/#/terms-of-use
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/area2-open
- group: company
  title: ''
  type: Twitter
  url: https://x.com/area2ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/area2-ai-corp
created: '2026-12-09'
description: 'Area2 (Area2 AI Corporation, Cambridge, Massachusetts) builds a human presence layer for AI: it reads interaction dynamics such as typing timing, rhythm, pauses and micro-corrections from inputs an application already has, never the typed content, and encodes them into a real-time, privacy-first Perceptive Snapshot / Presence signal (readiness, flow, stability) that AI systems and agents use to adapt response depth, timing, autonomy and risk. Developers integrate through the A2 Collector SDKs for React and Angular, the A2 Auth token service and the A2 Perception Gateway (Relay) API at api.area2-ai.com, and Open Presence, an invitation-only developer preview that returns a collaboration policy for AI coding agents with a local read-only MCP server.'
jsonld:
- class_count: 1
  name: Area2 Context
  property_count: 1
  slug: area2-context
layout: provider
mcp_servers:
- description: Open Presence Local (Area2's reference implementation, public on GitLab) exposes a read-only local MCP server over stdio ("presence-pa --state PATH mcp") that returns the locally retained Open Presenc
  name: Open Presence Local MCP
  slug: open-presence-local-mcp
modified: '2026-12-09'
name: Area2
nav: Providers
network: true
overview: 'Area2 is listed with 1 API on the [APIs.io](https://apis.io/) network: Perception Gateway API. Tagged areas include Presence, Artificial Intelligence, Interaction, Privacy, and Developers.


  The Area2 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Area2''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: Area2 Plans Pricing
  plan_count: 0
  slug: area2-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Area2 Rate Limits
  slug: area2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Area2 API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: area2-rules
scopes:
- name: Area2 Scopes
  scope_count: 6
  slug: area2-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 42.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.98
  coverage:
    artifact_dirs: 30
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 78.5
    discoverability: 61.7
    operational_transparency: 69.0
  previous_composite: 44.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Area2 Authentication
  slug: area2-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Area2 Domain Security
  slug: area2-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: area2-get-presence-snapshot
  slug: area2-get-presence-snapshot
  url: https://artifacts.apis.io/area2/skills/area2-get-presence-snapshot.md
- name: area2-open-presence-policy
  slug: area2-open-presence-policy
  url: https://artifacts.apis.io/area2/skills/area2-open-presence-policy.md
slug: area2
tags:
- Presence
- Artificial Intelligence
- Interaction
- Privacy
- Developers
- Assistant
- Human-Computer Interaction
- Agents
- Typing Dynamics
- Context
website: https://area2.ai
---
