---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.sytex.io/api
  baseurl_source: declared
  description: Token-authenticated REST API of the Sytex platform, served per instance (app.sytex.io in the US, *.eu.sytex.io in Europe). Integrations create an API token in Settings > API tokens (Client ID + Client
  name: Sytex REST API
  slug: sytex-rest-api
- description: 'Official hosted Model Context Protocol server run by Sytex at https://mcp.sytex.io/mcp (https://mcp.eu.sytex.io/mcp for organizations hosted in Europe). Each person connects with their own Sytex user '
  name: Sytex MCP Server
  slug: sytex-mcp-server
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/sytex/mcp/sytex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sytex-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/sytex/plans/sytex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sytex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sytex/rules/sytex-rules.yml
  title: ''
  type: Spectral
  url: rules/sytex-rules.yml
- group: design
  href: https://artifacts.apis.io/sytex/json-ld/sytex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sytex-context.jsonld
- group: design
  href: https://artifacts.apis.io/sytex/vocabulary/sytex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sytex-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sytex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sytex/data-model/sytex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sytex-data-model.yml
- group: build
  href: https://artifacts.apis.io/sytex/cli/sytex-cli.yml
  title: ''
  type: CLI
  url: cli/sytex-cli.yml
- group: operate
  href: https://artifacts.apis.io/sytex/changelog/sytex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sytex-changelog.yml
- group: design
  href: https://artifacts.apis.io/sytex/conventions/sytex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sytex-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oneleet.com/sytex
- group: auth
  href: https://artifacts.apis.io/sytex/authentication/sytex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sytex-authentication.yml
- group: design
  href: https://artifacts.apis.io/sytex/conformance/sytex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sytex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sytex/llms/sytex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sytex-llms.txt
- group: other
  href: https://artifacts.apis.io/sytex/a2a/sytex-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sytex-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sytex/well-known/sytex-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sytex-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sytex/well-known/sytex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sytex-well-known.yml
- group: other
  href: https://artifacts.apis.io/sytex/hosts/sytex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sytex-hosts.yml
- group: build
  href: https://artifacts.apis.io/sytex/integrations/sytex-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sytex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sytex/vendors/sytex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sytex-vendors.yml
- group: build
  href: https://artifacts.apis.io/sytex/packages/sytex-packages.yml
  title: ''
  type: SDKs
  url: packages/sytex-packages.yml
- group: build
  href: https://artifacts.apis.io/sytex/packages/sytex-packages.yml
  title: ''
  type: Packages
  url: packages/sytex-packages.yml
- group: auth
  href: https://artifacts.apis.io/sytex/security/sytex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sytex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sytex/security/sytex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sytex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sytex/security/sytex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sytex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sytex.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sytex.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sytex.io/en/
- group: operate
  title: ''
  type: Support
  url: https://help.sytex.io/en/articles/17760197-support-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sytex.io/p/Ip3mi97gEavo3w/Get-Started
- group: company
  title: ''
  type: Blog
  url: https://www.sytex.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sytex.io/changelog/sytex-updates-2026
- group: build
  title: ''
  type: Integrations
  url: https://sytex.io/integrations
- group: start
  title: ''
  type: Login
  url: https://auth.sytex.io/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sytex
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sytex.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sytex.io/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://sytex.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sytex.io/data-deletion
- group: other
  title: ''
  type: DataResidency
  url: https://sytex.io/security
created: '2026-12-23'
description: 'Sytex is a field operations platform for telecommunications, energy, construction, mining and oil & gas teams that run infrastructure projects: no-code workflow templates, work orders and tasks, digital field forms with photo evidence, materials and warehouse tracking, sites and network elements, dashboards, AI review and agents, and automations. Integrations use a token-authenticated REST API at app.sytex.io/api (API access is enabled on request and metered in credits per call), automations that can be run over HTTP, a first-party sytex CLI with agent skills, and an official remote MCP server (mcp.sytex.io, mcp.eu.sytex.io) secured with OAuth for Claude, ChatGPT, Copilot Studio, Claude Code and Codex. Backed by Y Combinator.'
image: https://sytex.io/assets/og/home.jpg
json_schemas:
- name: PostApiAutomationAutomationuuidRunRequest
  property_count: 2
  slug: sytex-post-api-automation-automationuuid-run-request
jsonld:
- class_count: 1
  name: Sytex Context
  property_count: 2
  slug: sytex-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sytex.io requiring OAuth.
  name: Sytex MCP Server
  slug: sytex-mcp-server
modified: '2026-12-24'
name: Sytex
nav: Providers
network: true
overview: 'Sytex is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Field Operations, Field Service Management, Telecommunications, and Infrastructure.


  The Sytex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sytex''s developer surface includes CLI, changelog, authentication, documentation, support, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Sytex Plans Pricing
  plan_count: 1
  slug: sytex-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Sytex Rate Limits
  slug: sytex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Sytex API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: sytex-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 20.4
      score: 37.8
      weight: 0.15
    base: 46.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sytex Authentication
  slug: sytex-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sytex Domain Security
  slug: sytex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sytex Vulnerability Disclosure
  slug: sytex-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sytex Trust Center
  slug: sytex-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: run-automation-via-api
  slug: sytex-run-automation-via-api
  url: https://artifacts.apis.io/sytex/skills/sytex-run-automation-via-api.md
slug: sytex
tags:
- Company
- Field Operations
- Field Service Management
- Telecommunications
- Infrastructure
- Workflow Automation
- Work Orders
- MCP
- CLI
website: https://www.sytex.io
---
