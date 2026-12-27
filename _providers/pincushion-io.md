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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server (OAuth sign-in or license-key bearer) and a local stdio server (npx -y pincushion-mcp@latest) exposing tools to read feedback pins, claim and resolve them, create cri
  name: Pincushion MCP Server
  slug: pincushion-mcp-server
- baseURL: https://dpsqzszdviltqvethxbr.supabase.co/functions/v1
  baseurl_source: declared
  description: 'REST contract documented by Pincushion for automations: create, list and resolve pins on one sync-annotations endpoint, authenticated with a license key in the x-license-key header. Hosted on the Supa'
  name: Pincushion Sync Annotations REST API
  slug: pincushion-sync-annotations-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/pincushion-io/plans/pincushion-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pincushion-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pincushion-io/rules/pincushion-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pincushion-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pincushion-io/json-ld/pincushion-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pincushion-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pincushion-io/vocabulary/pincushion-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pincushion-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pincushion-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pincushion-io/data-model/pincushion-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pincushion-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/pincushion-io/cli/pincushion-io-cli.yml
  title: ''
  type: CLI
  url: cli/pincushion-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/pincushion-io/changelog/pincushion-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pincushion-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pincushion-io/conventions/pincushion-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pincushion-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pincushion-io/conventions/pincushion-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pincushion-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/pincushion-io/sandbox/pincushion-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pincushion-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/pincushion-io/authentication/pincushion-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pincushion-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pincushion-io/scopes/pincushion-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pincushion-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pincushion-io/lifecycle/pincushion-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pincushion-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pincushion-io/conformance/pincushion-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pincushion-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/pincushion-io/overlays/pincushion-io-sync-annotations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pincushion-io-sync-annotations-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pincushion-io/llms/pincushion-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pincushion-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pincushion-io/mcp/pincushion-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pincushion-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pincushion-io/mcp/pincushion-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pincushion-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pincushion-io/well-known/pincushion-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pincushion-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pincushion-io/hosts/pincushion-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pincushion-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pincushion-io/integrations/pincushion-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pincushion-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pincushion-io/vendors/pincushion-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pincushion-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pincushion-io/packages/pincushion-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pincushion-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pincushion-io/packages/pincushion-io-packages.yml
  title: ''
  type: Packages
  url: packages/pincushion-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pincushion-io/security/pincushion-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pincushion-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pincushion.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pincushion.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.pincushion.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pincushion.io/for/claude-code-quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jcooley8/pincushion-plugin
- group: start
  title: ''
  type: Login
  url: https://www.pincushion.io/login
- group: start
  title: ''
  type: SignUp
  url: https://www.pincushion.io/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pincushion.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pincushion.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pincushion.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.pincushion.io/support
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pincushion.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.pincushion.io/api/mcp
  - status: 200
    url: https://pincushion.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Pincushion turns visual feedback on a live web page into work a coding agent can ship. Stakeholders, clients and teammates drop pins on a page; each pin carries the URL, selector, screenshot, DOM context, viewport, thread and acceptance criteria, and a developer's agent (Claude Code, Cursor, Codex, VS Code, Windsurf and others) reads it through the Pincushion MCP server -- hosted at https://www.pincushion.io/api/mcp or run locally with npx pincushion-mcp -- and lands the change in the repo. A small REST contract on the same sync endpoint lets automations create, list and resolve pins.
image: https://www.pincushion.io/og-image-v4.png
json_schemas:
- name: GetFunctionsV1SyncAnnotationsResponse
  property_count: 3
  slug: pincushion-io-get-functions-v1-sync-annotations-response
jsonld:
- class_count: 1
  name: Pincushion Io Context
  property_count: 3
  slug: pincushion-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.pincushion.io requiring OAuth; 74 tools listed.
  name: Pincushion MCP Server
  slug: pincushion-mcp
modified: '2026-12-25'
name: Pincushion
nav: Providers
network: true
overview: 'Pincushion is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Sync Annotations REST API, and 1 more. Tagged areas include Company, Visual Feedback, MCP, AI Coding Agents, and Website Feedback.


  The Pincushion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pincushion''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: Pincushion Plans Pricing
  plan_count: 4
  slug: pincushion-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Pincushion Rate Limits
  slug: pincushion-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pincushion API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pincushion-io-rules
scopes:
- name: Pincushion Scopes
  scope_count: 13
  slug: pincushion-io-scopes
  summary_line: 13 scopes
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 45.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pincushion Authentication
  slug: pincushion-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Pincushion Domain Security
  slug: pincushion-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 8
skills:
- name: critique
  slug: pincushion-io-critique
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-critique.md
- name: doctor
  slug: pincushion-io-doctor
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-doctor.md
- name: feedback-summary
  slug: pincushion-io-feedback-summary
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-feedback-summary.md
- name: implement
  slug: pincushion-io-implement
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-implement.md
- name: pins
  slug: pincushion-io-pins
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-pins.md
- name: resolve
  slug: pincushion-io-resolve
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-resolve.md
- name: send-feedback
  slug: pincushion-io-send-feedback
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-send-feedback.md
- name: setup
  slug: pincushion-io-setup
  url: https://artifacts.apis.io/pincushion-io/skills/pincushion-io-setup.md
slug: pincushion-io
tags:
- Company
- Visual Feedback
- MCP
- AI Coding Agents
- Website Feedback
- Design QA
- Developer Tools
- Bug Reporting
website: https://pincushion.io/
---
