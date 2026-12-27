---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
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
  score: 46.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.easyenv.io/v1
  baseurl_source: declared
  description: 'REST API behind the EasyEnv dashboard, opened to partners and scripts for the interview flow: list the Tests in an account, invite a candidate to a take-home assignment, follow the interview as the ca'
  name: EasyEnv REST API
  slug: easyenv-rest-api
- description: 'Remote streamable-HTTP MCP server that lets Claude, ChatGPT, Gemini, Cursor, VS Code and other MCP clients work in EasyEnv as the signed-in user: plan and create tests and labs, invite candidates, sta'
  name: EasyEnv MCP Server
  slug: easyenv-mcp-server
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/easyenv-io/plans/easyenv-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easyenv-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/easyenv-io/rules/easyenv-io-rules.yml
  title: ''
  type: Spectral
  url: rules/easyenv-io-rules.yml
- group: design
  href: https://artifacts.apis.io/easyenv-io/json-ld/easyenv-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easyenv-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/easyenv-io/vocabulary/easyenv-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easyenv-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/easyenv-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/easyenv-io/data-model/easyenv-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easyenv-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/easyenv-io/cli/easyenv-io-cli.yml
  title: ''
  type: CLI
  url: cli/easyenv-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/easyenv-io/changelog/easyenv-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/easyenv-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/easyenv-io/conventions/easyenv-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/easyenv-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/easyenv-io/authentication/easyenv-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easyenv-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/easyenv-io/scopes/easyenv-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/easyenv-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.easyenv.io/status/main
- group: design
  href: https://artifacts.apis.io/easyenv-io/lifecycle/easyenv-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easyenv-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/easyenv-io/errors/easyenv-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/easyenv-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/easyenv-io/conformance/easyenv-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easyenv-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easyenv-io/llms/easyenv-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyenv-io-llms.txt
- group: build
  href: https://artifacts.apis.io/easyenv-io/mcp/easyenv-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/easyenv-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/easyenv-io/mcp/easyenv-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/easyenv-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/easyenv-io/well-known/easyenv-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easyenv-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/easyenv-io/hosts/easyenv-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/easyenv-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/easyenv-io/integrations/easyenv-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/easyenv-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/easyenv-io/vendors/easyenv-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/easyenv-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/easyenv-io/packages/easyenv-io-packages.yml
  title: ''
  type: SDKs
  url: packages/easyenv-io-packages.yml
- group: build
  href: https://artifacts.apis.io/easyenv-io/packages/easyenv-io-packages.yml
  title: ''
  type: Packages
  url: packages/easyenv-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://easyenv.io/security
- group: auth
  href: https://artifacts.apis.io/easyenv-io/security/easyenv-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyenv-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easyenv.io/
- group: docs
  title: ''
  type: Documentation
  url: https://easyenv.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://easyenv.io/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://easyenv.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://easyenv.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://easyenv.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://easyenv.io/support
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.easyenv.io/auth/sign-up?source=engineering
- group: start
  title: ''
  type: Login
  url: https://dashboard.easyenv.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easyenv.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easyenv.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/donedeploy
- group: build
  title: ''
  type: Integrations
  url: https://easyenv.io/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://easyenv.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://easyenv.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://easyenv.io/security
created: '2026-12-24'
description: EasyEnv is a platform for technical hiring and cloud development environments, run by DoneDeploy. It provisions production-like Linux machines on demand for live and take-home coding interviews, shared engineering labs, hands-on courses and auto-graded challenges, and AI agents. Developers can reach it through a REST API for the interview flow (list Tests, invite candidates, follow progress, read the reviewer's decision) authenticated with a service token, a remote OAuth-protected MCP server for AI assistants, and the open-source easyenv CLI for labs and machines.
image: https://easyenv.io/opengraph-image?220307648f21fee1
json_schemas:
- name: GetV1AccountsResponse
  property_count: 4
  slug: easyenv-io-get-v1-accounts-response
- name: GetV1ProfilesMeServiceTokenResponse
  property_count: 1
  slug: easyenv-io-get-v1-profiles-me-service-token-response
jsonld:
- class_count: 3
  name: Easyenv Io Context
  property_count: 6
  slug: easyenv-io-context
layout: provider
mcp_servers:
- description: Remote MCP server that lets Claude, ChatGPT, Gemini, Cursor, VS Code and other MCP clients work in EasyEnv as the signed-in user.
  name: EasyEnv MCP Server
  slug: io-github-donedeploy-easyenv
modified: '2026-12-25'
name: EasyEnv
nav: Providers
network: true
overview: 'EasyEnv is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Technical Hiring, Interviews, Cloud Development Environments, and Developer Tools.


  The EasyEnv catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EasyEnv''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: EasyEnv Plans Pricing
  plan_count: 11
  slug: easyenv-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: EasyEnv Rate Limits
  slug: easyenv-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: EasyEnv API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: easyenv-io-rules
scopes:
- name: EasyEnv Scopes
  scope_count: 1
  slug: easyenv-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    base: 48.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.15
  coverage:
    artifact_dirs: 27
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 42.9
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EasyEnv Authentication
  slug: easyenv-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EasyEnv Domain Security
  slug: easyenv-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: easyenv-resolve-account
  slug: easyenv-io-resolve-account
  url: https://artifacts.apis.io/easyenv-io/skills/easyenv-io-resolve-account.md
slug: easyenv-io
tags:
- Company
- Technical Hiring
- Interviews
- Cloud Development Environments
- Developer Tools
- MCP
- CLI
- Recruiting
- Linux
website: https://easyenv.io/
---
