---
access_model:
  confidence: high
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 39.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://{serve-host}:5000
  baseurl_source: declared
  description: Local HTTP/JSON API served by the PLCWare Windows app (TIAOpenness.exe serve) on the TIA Portal machine, default port 5000 on localhost, optionally bound to 0.0.0.0 for remote clients. It drives TIA P
  name: PLCWare TIA Openness API
  slug: plcware-tia-openness-api
artifact_total: 24
common:
- group: operate
  href: https://artifacts.apis.io/plcware-io/rate-limits/plcware-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plcware-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plcware-io/plans/plcware-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plcware-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plcware-io/rules/plcware-io-rules.yml
  title: ''
  type: Spectral
  url: rules/plcware-io-rules.yml
- group: design
  href: https://artifacts.apis.io/plcware-io/json-ld/plcware-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plcware-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/plcware-io/vocabulary/plcware-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plcware-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plcware-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plcware-io/data-model/plcware-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plcware-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/plcware-io/cli/plcware-io-cli.yml
  title: ''
  type: CLI
  url: cli/plcware-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/plcware-io/changelog/plcware-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plcware-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/plcware-io/conventions/plcware-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plcware-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/plcware-io/sandbox/plcware-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plcware-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://plcware.io/en/docs/support-policy
- group: auth
  href: https://artifacts.apis.io/plcware-io/security/plcware-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plcware-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plcware-io/authentication/plcware-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plcware-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/plcware-io/lifecycle/plcware-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plcware-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plcware-io/errors/plcware-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/plcware-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/plcware-io/conformance/plcware-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plcware-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/plcware-io/mcp/plcware-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plcware-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plcware-io/mcp/plcware-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plcware-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plcware-io/well-known/plcware-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plcware-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/plcware-io/hosts/plcware-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plcware-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/plcware-io/integrations/plcware-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plcware-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plcware-io/vendors/plcware-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plcware-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/plcware-io/packages/plcware-io-packages.yml
  title: ''
  type: SDKs
  url: packages/plcware-io-packages.yml
- group: build
  href: https://artifacts.apis.io/plcware-io/packages/plcware-io-packages.yml
  title: ''
  type: Packages
  url: packages/plcware-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://plcware.io/
- group: docs
  title: ''
  type: Documentation
  url: https://plcware.io/en/docs/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://plcware.io/en/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://plcware.io/en
- group: start
  title: ''
  type: SignUp
  url: https://plcware.io/en/trial
- group: start
  title: ''
  type: Login
  url: https://plcware.io/en/panel
- group: operate
  title: ''
  type: Support
  url: https://plcware.io/en/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/renanlido/tia-openness/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/renanlido
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/renanlido/tia-harness
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plcware.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plcware.io/en/privacy
- group: commercial
  title: ''
  type: License
  url: https://plcware.io/en/eula
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plcware.io/en/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://plcware.io/en/privacy
- group: auth
  href: https://artifacts.apis.io/plcware-io/security/plcware-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plcware-io-domain-security.yml
created: '2026-12-25'
description: PLCWare is a Windows desktop app from Nextech Digital Solutions LTDA (Brazil) that automates Siemens TIA Portal V16 to V21 through TIA Portal Openness. Its local serve process exposes an HTTP/JSON API, and the open-source tia MCP server (npm @renanlido/tia-openness-mcp, listed in the official MCP Registry as "PLCWare - TIA Portal (tia)") lets AI assistants such as Claude, Codex and Gemini create TIA projects, configure hardware, write LAD/FBD/SCL/GRAPH logic, compile, and download to a physical PLC, with every download, upload and online action held behind a human approval gate. Licensed per seat (Basic, Pro, Enterprise) with a 30-day trial.
image: https://plcware.io/og/en.png
json_schemas:
- name: GetCatalogResponse
  property_count: 3
  slug: plcware-io-get-catalog-response
- name: PostPlcsPlcImportRequest
  property_count: 2
  slug: plcware-io-post-plcs-plc-import-request
- name: PostPlcsPlcImportResponse
  property_count: 1
  slug: plcware-io-post-plcs-plc-import-response
- name: PostPlcsPlcSourceRequest
  property_count: 4
  slug: plcware-io-post-plcs-plc-source-request
- name: PostPlcsPlcSourceResponse
  property_count: 4
  slug: plcware-io-post-plcs-plc-source-response
- name: PostPlcsPlcTypesImportRequest
  property_count: 1
  slug: plcware-io-post-plcs-plc-types-import-request
jsonld:
- class_count: 7
  name: Plcware Io Context
  property_count: 14
  slug: plcware-io-context
layout: provider
mcp_servers:
- description: MCP server (stdio) — thin HTTP client over the TIA Openness `serve` API. Zero Openness/net48 references.
  name: PLCWare MCP Server
  slug: tia
modified: '2026-12-25'
name: PLCWare
nav: Providers
network: true
overview: 'PLCWare is listed with 1 API on the [APIs.io](https://apis.io/) network: TIA Openness API. Tagged areas include Company, Industrial Automation, PLC, Siemens TIA Portal, and MCP.


  The PLCWare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PLCWare''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: PLCWare Plans Pricing
  plan_count: 4
  slug: plcware-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: PLCWare Rate Limits
  slug: plcware-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: PLCWare API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: plcware-io-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 49.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.1
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 26.7
    developer_ergonomics: 67.4
    discoverability: 65.0
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PLCWare Authentication
  slug: plcware-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PLCWare Domain Security
  slug: plcware-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PLCWare Vulnerability Disclosure
  slug: plcware-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 9
skills:
- name: cpu-select
  slug: plcware-io-cpu-select
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-cpu-select.md
- name: spec-plan
  slug: plcware-io-spec-plan
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-spec-plan.md
- name: spec-validate
  slug: plcware-io-spec-validate
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-spec-validate.md
- name: tia-backup
  slug: plcware-io-tia-backup
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-tia-backup.md
- name: tia-handoff
  slug: plcware-io-tia-handoff
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-tia-handoff.md
- name: tia-init
  slug: plcware-io-tia-init
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-tia-init.md
- name: tia-review
  slug: plcware-io-tia-review
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-tia-review.md
- name: tia-scaffold
  slug: plcware-io-tia-scaffold
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-tia-scaffold.md
- name: tia-verify
  slug: plcware-io-tia-verify
  url: https://artifacts.apis.io/plcware-io/skills/plcware-io-tia-verify.md
slug: plcware-io
tags:
- Company
- Industrial Automation
- PLC
- Siemens TIA Portal
- MCP
- AI Agents
- Manufacturing
- Desktop API
website: https://plcware.io/
---
