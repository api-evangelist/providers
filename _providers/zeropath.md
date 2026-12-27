---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 191
  human_in_the_loop: 7
  name: ZeroPath Agentic Access
  operation_count: 317
  slug: zeropath-agentic-access
  summary_line: 317 operations · 191 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: 'A hosted remote MCP server at https://zeropath.com/mcp (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) plus a local stdio server, exposing issue triage, scan, repository, code, '
  name: ZeroPath MCP Server
  slug: zeropath-mcp
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for agent-driven patch management and PR creation
  name: ZeroPath Agent API
  slug: zeropath-agent-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to application context and metadata
  name: ZeroPath App Info API
  slug: zeropath-appinfo-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for authenticated asynchronous code scans over supplied code input
  name: ZeroPath Async Code Scans API
  slug: zeropath-async-code-scans-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: On-demand CI/CD posture and coverage assessment
  name: ZeroPath CI/CD Security API
  slug: zeropath-ci-cd-security-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for repository code inspection
  name: ZeroPath Code API
  slug: zeropath-code-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for scanning container images and managing their monitoring
  name: ZeroPath Container Scanning API
  slug: zeropath-container-scanning-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Read-only cryptography inventory and post-quantum readiness collected by full scans, with CycloneDX CBOM export
  name: ZeroPath Cryptography Inventory API
  slug: zeropath-cryptography-inventory-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: CRUD operations for saved custom report filter configurations
  name: ZeroPath Custom Reports API
  slug: zeropath-custom-reports-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for browsing and enabling curated custom sink declaration packs
  name: ZeroPath Custom Sink Packs API
  slug: zeropath-custom-sink-packs-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for managing custom security sink declarations
  name: ZeroPath Custom Sinks API
  slug: zeropath-custom-sinks-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for browsing and enabling curated custom source declaration packs
  name: ZeroPath Custom Source Packs API
  slug: zeropath-custom-source-packs-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for managing custom security source declarations
  name: ZeroPath Custom Sources API
  slug: zeropath-custom-sources-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for searching API endpoints
  name: ZeroPath Endpoints API
  slug: zeropath-endpoints-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to installations
  name: ZeroPath Installations API
  slug: zeropath-installations-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for reading data from third-party integrations (Wiz CSPM)
  name: ZeroPath Integrations API
  slug: zeropath-integrations-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to issues
  name: ZeroPath Issues API
  slug: zeropath-issues-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to organizations
  name: ZeroPath Organizations API
  slug: zeropath-organizations-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to referrals
  name: ZeroPath Referrals API
  slug: zeropath-referrals-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for generating security reports
  name: ZeroPath Reports API
  slug: zeropath-reports-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to repositories
  name: ZeroPath Repositories API
  slug: zeropath-repositories-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Manage repository, organization, and tag context for scans
  name: ZeroPath Repository Context API
  slug: zeropath-repository-context-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for the automated rescan agent to verify and report issues
  name: ZeroPath Rescan Agent API
  slug: zeropath-rescan-agent-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to custom security rules
  name: ZeroPath Rules API
  slug: zeropath-rules-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for configuring per-application runtime inputs and managing runtime validation runs
  name: ZeroPath Runtime Validation API
  slug: zeropath-runtime-validation-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Software Composition Analysis
  name: ZeroPath SCA API
  slug: zeropath-sca-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to scanner settings
  name: ZeroPath Scanner Settings API
  slug: zeropath-scannersettings-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to scans
  name: ZeroPath Scans API
  slug: zeropath-scans-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to schedules
  name: ZeroPath Schedules API
  slug: zeropath-schedules-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: 'Operations for the Security Compass (SD Elements) integration: map SD Elements projects to repositories, sync countermeasures into scanning rules, and read the coverage audit'
  name: ZeroPath Security Compass API
  slug: zeropath-security-compass-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to stats
  name: ZeroPath Stats API
  slug: zeropath-stats-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: 'Read-only supply-chain intel: look up an npm or PyPI package before installing it, and list detections, exposure and campaigns'
  name: ZeroPath Supply chain API
  slug: zeropath-supply-chain-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Tag configuration and repository membership management
  name: ZeroPath Tags API
  slug: zeropath-tags-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations related to teams and permissions
  name: ZeroPath Teams API
  slug: zeropath-teams-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for reading and editing the per-application threat model that steers ZeroPath investigation, validation, and triage agents
  name: ZeroPath Threat Model API
  slug: zeropath-threat-model-api
- baseURL: https://zeropath.com
  baseurl_source: declared
  description: Operations for searching vulnerabilities
  name: ZeroPath Vulnerabilities API
  slug: zeropath-vulnerabilities-api
artifact_total: 63
asyncapis:
- description: ''
  name: Zeropath Webhook Events
  slug: zeropath-webhook-events
common:
- group: agent
  href: https://artifacts.apis.io/zeropath/agentic-access/zeropath-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zeropath-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zeropath/plans/zeropath-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeropath-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zeropath/rules/zeropath-rules.yml
  title: ''
  type: Spectral
  url: rules/zeropath-rules.yml
- group: design
  href: https://artifacts.apis.io/zeropath/json-ld/zeropath-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zeropath-context.jsonld
- group: design
  href: https://artifacts.apis.io/zeropath/vocabulary/zeropath-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zeropath-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zeropath/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zeropath/asyncapi/zeropath-webhook-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/zeropath-webhook-events.yml
- group: design
  href: https://artifacts.apis.io/zeropath/data-model/zeropath-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zeropath-data-model.yml
- group: build
  href: https://artifacts.apis.io/zeropath/cli/zeropath-cli.yml
  title: ''
  type: CLI
  url: cli/zeropath-cli.yml
- group: operate
  href: https://artifacts.apis.io/zeropath/changelog/zeropath-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zeropath-changelog.yml
- group: design
  href: https://artifacts.apis.io/zeropath/conventions/zeropath-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zeropath-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zeropath.com/trust-center
- group: auth
  href: https://artifacts.apis.io/zeropath/security/zeropath-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zeropath-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zeropath/security/zeropath-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zeropath-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zeropath/security/zeropath-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zeropath-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zeropath/scopes/zeropath-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zeropath-scopes.yml
- group: operate
  href: https://artifacts.apis.io/zeropath/lifecycle/zeropath-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zeropath-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zeropath/lifecycle/zeropath-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zeropath-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zeropath/errors/zeropath-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zeropath-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zeropath/conformance/zeropath-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeropath-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zeropath/llms/zeropath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeropath-llms.txt
- group: build
  href: https://artifacts.apis.io/zeropath/mcp/zeropath-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/zeropath-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zeropath/mcp/zeropath-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zeropath-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zeropath/well-known/zeropath-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeropath-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeropath/hosts/zeropath-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zeropath-hosts.yml
- group: build
  href: https://artifacts.apis.io/zeropath/integrations/zeropath-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zeropath-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zeropath/vendors/zeropath-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zeropath-vendors.yml
- group: build
  href: https://artifacts.apis.io/zeropath/packages/zeropath-packages.yml
  title: ''
  type: SDKs
  url: packages/zeropath-packages.yml
- group: build
  href: https://artifacts.apis.io/zeropath/packages/zeropath-packages.yml
  title: ''
  type: Packages
  url: packages/zeropath-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://zeropath.com/trust-center
- group: auth
  href: https://artifacts.apis.io/zeropath/authentication/zeropath-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeropath-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zeropath/security/zeropath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeropath-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeropath.com
- group: docs
  title: ''
  type: Documentation
  url: https://zeropath.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://zeropath.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://zeropath.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://zeropath.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeropathai
- group: start
  title: ''
  type: Login
  url: https://zeropath.com/app
- group: commercial
  title: ''
  type: Pricing
  url: https://zeropath.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeropath.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeropath.com/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://zeropath.com/docs/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.zeropath.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zeropath.com
- group: other
  title: ''
  type: DataResidency
  url: https://zeropath.com/trust-center
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zeropath.com/trust-center
created: '2026-12-24'
description: ZeroPath is a Y Combinator-backed, AI-native application security platform that combines static analysis (SAST) with autofix, software composition analysis with reachability, container scanning, secret detection, IaC security, PR reviews and runtime validation. It exposes a REST API for managing organizations, repositories, scans, issues, rules and reports, a hosted OAuth-protected MCP server, a CLI and outbound webhooks.
image: https://zeropath.com/favicon.ico
json_schemas:
- name: CicdListOutput
  property_count: 7
  slug: zeropath-cicd-list-output
- name: CicdRepositoryState
  property_count: 0
  slug: zeropath-cicd-repository-state
- name: CountScaVulnerabilitiesInput
  property_count: 17
  slug: zeropath-count-sca-vulnerabilities-input
- name: IssueDetail
  property_count: 98
  slug: zeropath-issue-detail
- name: Issue
  property_count: 53
  slug: zeropath-issue
- name: IssuesListResponse
  property_count: 5
  slug: zeropath-issues-list-response
- name: ListIssuesInput
  property_count: 19
  slug: zeropath-list-issues-input
- name: ScaVulnerability
  property_count: 12
  slug: zeropath-sca-vulnerability
- name: ScanItem
  property_count: 29
  slug: zeropath-scan-item
- name: ScannerSettingsUpdateRequest
  property_count: 0
  slug: zeropath-scanner-settings-update-request
- name: ScannerSettingsUpdateResponse
  property_count: 3
  slug: zeropath-scanner-settings-update-response
- name: SecurityPostureResponse
  property_count: 5
  slug: zeropath-security-posture-response
jsonld:
- class_count: 120
  name: Zeropath Context
  property_count: 463
  slug: zeropath-context
layout: provider
mcp_servers:
- description: Remote MCP server at zeropath.com requiring OAuth; 38 tools listed.
  name: ZeroPath MCP Server
  slug: zeropath-mcp-server
modified: '2026-12-24'
name: ZeroPath
nav: Providers
network: true
overview: 'ZeroPath publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Agent API, App Info API, Async Code Scans API, and 33 more. Tagged areas include Company, Application Security, SAST, Software Composition Analysis, and DevSecOps.


  The ZeroPath catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ZeroPath''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: ZeroPath Plans Pricing
  plan_count: 3
  slug: zeropath-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: ZeroPath Rate Limits
  slug: zeropath-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ZeroPath API Rules
  rule_count: 46
  severity_counts:
    error: 31
    hint: 0
    info: 4
    warn: 11
  slug: zeropath-rules
scopes:
- name: ZeroPath Scopes
  scope_count: 2
  slug: zeropath-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.02
      facet: regulatory
      mean: 15.1
      score: 48.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: ZeroPath Authentication
  slug: zeropath-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ZeroPath Domain Security
  slug: zeropath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ZeroPath Vulnerability Disclosure
  slug: zeropath-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ZeroPath Trust Center
  slug: zeropath-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: zeropath-run-repository-scan
  slug: zeropath-run-repository-scan
  url: https://artifacts.apis.io/zeropath/skills/zeropath-run-repository-scan.md
- name: zeropath-scan-container-image
  slug: zeropath-scan-container-image
  url: https://artifacts.apis.io/zeropath/skills/zeropath-scan-container-image.md
- name: zeropath-triage-issues
  slug: zeropath-triage-issues
  url: https://artifacts.apis.io/zeropath/skills/zeropath-triage-issues.md
slug: zeropath
tags:
- Company
- Application Security
- SAST
- Software Composition Analysis
- DevSecOps
- Vulnerability Management
- Artificial Intelligence
- MCP
website: https://zeropath.com
---
