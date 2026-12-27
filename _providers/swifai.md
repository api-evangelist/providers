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
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.swifteam.com
  baseurl_source: declared
  description: The Swif.ai public REST API lets an organization read and manage its devices, device applications and extensions, device extension attributes, employees, teams, employee groups, command and script exe
  name: Swif.ai Public API
  slug: swif-public-api
- description: 'A remote Model Context Protocol server that connects AI assistants such as Claude, ChatGPT, Grok, Claude Code and Codex to a Swif tenant, answering questions about devices, compliance verdicts, apps, '
  name: Swif.ai MCP Server
  slug: swif-mcp-server
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/swifai/mcp/swifai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swifai-mcp.yml
- group: build
  href: https://artifacts.apis.io/swifai/integrations/swifai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swifai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/swifai/rate-limits/swifai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swifai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swifai/plans/swifai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swifai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swifai/rules/swifai-rules.yml
  title: ''
  type: Spectral
  url: rules/swifai-rules.yml
- group: design
  href: https://artifacts.apis.io/swifai/json-ld/swifai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swifai-context.jsonld
- group: design
  href: https://artifacts.apis.io/swifai/vocabulary/swifai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swifai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swifai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swifai/data-model/swifai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swifai-data-model.yml
- group: build
  href: https://artifacts.apis.io/swifai/cli/swifai-cli.yml
  title: ''
  type: CLI
  url: cli/swifai-cli.yml
- group: operate
  href: https://artifacts.apis.io/swifai/changelog/swifai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swifai-changelog.yml
- group: design
  href: https://artifacts.apis.io/swifai/conventions/swifai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swifai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.swif.ai/
- group: auth
  href: https://artifacts.apis.io/swifai/authentication/swifai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swifai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/swifai/scopes/swifai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/swifai-scopes.yml
- group: design
  href: https://artifacts.apis.io/swifai/lifecycle/swifai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swifai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swifai/errors/swifai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/swifai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/swifai/conformance/swifai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swifai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swifai/llms/swifai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swifai-llms.txt
- group: auth
  href: https://artifacts.apis.io/swifai/well-known/swifai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swifai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/swifai/well-known/swifai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swifai-well-known.yml
- group: other
  href: https://artifacts.apis.io/swifai/hosts/swifai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swifai-hosts.yml
- group: other
  href: https://artifacts.apis.io/swifai/vendors/swifai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swifai-vendors.yml
- group: build
  href: https://artifacts.apis.io/swifai/packages/swifai-packages.yml
  title: ''
  type: SDKs
  url: packages/swifai-packages.yml
- group: build
  href: https://artifacts.apis.io/swifai/packages/swifai-packages.yml
  title: ''
  type: Packages
  url: packages/swifai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.swif.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.swif.ai/resources/security
- group: auth
  href: https://artifacts.apis.io/swifai/security/swifai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/swifai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/swifai/security/swifai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swifai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swif.ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.swif.ai/en/collections/9444678-apis
- group: docs
  title: ''
  type: APIReference
  url: https://help.swif.ai/en/articles/9341271-public-apis-device-and-evidence-retrieval
- group: start
  title: ''
  type: GettingStarted
  url: https://help.swif.ai/en/articles/9222136-public-apis-your-api-key-token-for-swif-ai
- group: operate
  title: ''
  type: Support
  url: https://help.swif.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.swif.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.swif.ai/en/collections/12497496-release-notes
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.swif.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.swif.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.swif.ai/?action=signup
- group: start
  title: ''
  type: Login
  url: https://app.swif.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swif.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swif.ai/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/swif_ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.swif.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.swif.ai/eu-data-residency
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.swif.ai/privacy-policy
created: '2026-12-23'
description: Swif.ai is a Y Combinator-backed unified endpoint management (UEM) and compliance automation platform that manages macOS, Windows, Linux, iOS and Android devices from one console, alongside identity and access management, shadow IT discovery, agentic security, vulnerability (CVE) reporting and trust-center tooling. It exposes a key-authenticated public REST API (api.swifteam.com, with an EU region at api.eu.swifteam.com) for devices, employees, teams, groups, command runs, audit trail and security reports, plus a remote OAuth-protected MCP server and a Swif CLI.
image: https://www.swif.ai/favicon.ico
json_schemas:
- name: GetRestfulOrganizationApiV1ScriptReportsReportidResponse
  property_count: 22
  slug: swifai-get-restful-organization-api-v1-script-reports-reportid-response
- name: GetRestfulOrganizationApiV1ScriptReportsResponse
  property_count: 26
  slug: swifai-get-restful-organization-api-v1-script-reports-response
- name: GetRestfulOrganizationEmployeesResponse
  property_count: 2
  slug: swifai-get-restful-organization-employees-response
- name: PostRestfulOrganizationApiV1VulnerabilitiesListRequest
  property_count: 13
  slug: swifai-post-restful-organization-api-v1-vulnerabilities-list-request
- name: PostRestfulOrganizationApiV1VulnerabilitiesSummaryRequest
  property_count: 5
  slug: swifai-post-restful-organization-api-v1-vulnerabilities-summary-request
- name: PostRestfulOrganizationApiV1VulnerabilitiesSummaryResponse
  property_count: 7
  slug: swifai-post-restful-organization-api-v1-vulnerabilities-summary-response
jsonld:
- class_count: 24
  name: Swifai Context
  property_count: 68
  slug: swifai-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server connecting Claude, ChatGPT, Grok, Claude Code and Codex to a Swif tenant (devices, compliance verdicts, apps, extensions, CVEs, supply chain findings, audit events, command '
  name: Swif.ai MCP Server
  slug: swif-ai-mcp-server
modified: '2026-12-24'
name: Swif.ai
nav: Providers
network: true
overview: 'Swif.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Public API, and 1 more. Tagged areas include Company, Device Management, Mobile Device Management, Unified Endpoint Management, and Compliance.


  The Swif.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swif.ai''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
plans:
- name: Swif.ai Plans Pricing
  plan_count: 6
  slug: swifai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Swif.ai Rate Limits
  slug: swifai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Swif.ai API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 6
  slug: swifai-rules
scopes:
- name: Swif.ai Scopes
  scope_count: 2
  slug: swifai-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.46
      facet: regulatory
      mean: 15.1
      score: 51.5
      weight: 0.15
    base: 57.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.84
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 71.4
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
    score: 51.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Swif.ai Authentication
  slug: swifai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Swif.ai Domain Security
  slug: swifai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Swif.ai Trust Center
  slug: swifai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: swifai-manage-employees
  slug: swifai-manage-employees
  url: https://artifacts.apis.io/swifai/skills/swifai-manage-employees.md
- name: swifai-manage-read-only-keys
  slug: swifai-manage-read-only-keys
  url: https://artifacts.apis.io/swifai/skills/swifai-manage-read-only-keys.md
- name: swifai-review-device-security
  slug: swifai-review-device-security
  url: https://artifacts.apis.io/swifai/skills/swifai-review-device-security.md
slug: swifai
tags:
- Company
- Device Management
- Mobile Device Management
- Unified Endpoint Management
- Compliance
- Security
- MCP
- Identity and Access Management
website: https://www.swif.ai
---
