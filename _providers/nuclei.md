---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 123
  human_in_the_loop: 4
  name: Nuclei Agentic Access
  operation_count: 279
  slug: nuclei-agentic-access
  summary_line: 279 operations · 123 acting · 4 human-in-the-loop
api_count: 7
apis:
- description: Nuclei is an open source vulnerability scanner from ProjectDiscovery that uses YAML-based templates to find security issues in APIs, web apps, and infrastructure.
  name: Nuclei
  slug: nuclei
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The agents API from Nuclei — 4 operation(s) for agents.
  name: Nuclei Agents API
  slug: nuclei-agents-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Asset API from Nuclei — 12 operation(s) for asset.
  name: Nuclei Asset API
  slug: nuclei-asset-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The assets API from Nuclei — 9 operation(s) for assets.
  name: Nuclei Assets API
  slug: nuclei-assets-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The automations API from Nuclei — 2 operation(s) for automations.
  name: Nuclei Automations API
  slug: nuclei-automations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The billing API from Nuclei — 1 operation(s) for billing.
  name: Nuclei Billing API
  slug: nuclei-billing-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The chaos API from Nuclei — 3 operation(s) for chaos.
  name: Nuclei Chaos API
  slug: nuclei-chaos-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The configurations API from Nuclei — 7 operation(s) for configurations.
  name: Nuclei Configurations API
  slug: nuclei-configurations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The deprecated API from Nuclei — 3 operation(s) for deprecated.
  name: Nuclei Deprecated API
  slug: nuclei-deprecated-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The domains API from Nuclei — 2 operation(s) for domains.
  name: Nuclei Domains API
  slug: nuclei-domains-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The elog API from Nuclei — 1 operation(s) for elog.
  name: Nuclei Elog API
  slug: nuclei-elog-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The enumeration API from Nuclei — 2 operation(s) for enumeration.
  name: Nuclei Enumeration API
  slug: nuclei-enumeration-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The enumerations API from Nuclei — 20 operation(s) for enumerations.
  name: Nuclei Enumerations API
  slug: nuclei-enumerations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The export API from Nuclei — 4 operation(s) for export.
  name: Nuclei Export API
  slug: nuclei-export-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The history API from Nuclei — 1 operation(s) for history.
  name: Nuclei History API
  slug: nuclei-history-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  conformant_ops: 1
  description: The internal API from Nuclei — 33 operation(s) for internal.
  name: Nuclei Internal API
  slug: nuclei-internal-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Leaks API from Nuclei — 5 operation(s) for leaks.
  name: Nuclei Leaks API
  slug: nuclei-leaks-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Payment API from Nuclei — 1 operation(s) for payment.
  name: Nuclei Payment API
  slug: nuclei-payment-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The results API from Nuclei — 7 operation(s) for results.
  name: Nuclei Results API
  slug: nuclei-results-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The retests API from Nuclei — 2 operation(s) for retests.
  name: Nuclei Retests API
  slug: nuclei-retests-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The scan API from Nuclei — 5 operation(s) for scan.
  name: Nuclei Scan API
  slug: nuclei-scan-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The scan_log API from Nuclei — 3 operation(s) for scan_log.
  name: Nuclei Scan Log API
  slug: nuclei-scan-log-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Scans API from Nuclei — 24 operation(s) for scans.
  name: Nuclei Scans API
  slug: nuclei-scans-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The stats API from Nuclei — 1 operation(s) for stats.
  name: Nuclei Stats API
  slug: nuclei-stats-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The tasks API from Nuclei — 2 operation(s) for tasks.
  name: Nuclei Tasks API
  slug: nuclei-tasks-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Team API from Nuclei — 2 operation(s) for team.
  name: Nuclei Team API
  slug: nuclei-team-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Template API from Nuclei — 4 operation(s) for template.
  name: Nuclei Template API
  slug: nuclei-template-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The template/v2 API from Nuclei — 1 operation(s) for template/v2.
  name: Nuclei Template/v2 API
  slug: nuclei-template-v2-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The templates API from Nuclei — 12 operation(s) for templates.
  name: Nuclei Templates API
  slug: nuclei-templates-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The usage API from Nuclei — 1 operation(s) for usage.
  name: Nuclei Usage API
  slug: nuclei-usage-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The User API from Nuclei — 3 operation(s) for user.
  name: Nuclei User API
  slug: nuclei-user-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The vuln API from Nuclei — 1 operation(s) for vuln.
  name: Nuclei Vuln API
  slug: nuclei-vuln-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Vulnerability API from Nuclei — 9 operation(s) for vulnerability.
  name: Nuclei Vulnerability API
  slug: nuclei-vulnerability-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Vulns API from Nuclei — 2 operation(s) for vulns.
  name: Nuclei Vulns API
  slug: nuclei-vulns-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The oauth API from Nuclei — 5 operation(s) for oauth.
  name: Nuclei OAUTH API
  slug: nuclei-oauth-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The signin API from Nuclei, for signin.
  name: Nuclei Signin API
  slug: nuclei-signin-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Users API from Nuclei, for users.
  name: Nuclei Users API
  slug: nuclei-users-api
artifact_total: 140
asyncapis:
- description: ''
  name: Nuclei Webhooks
  slug: nuclei-webhooks
collections:
- collection_type: open
  name: PDCP agents API
  slug: open-nuclei-agents-api
- collection_type: open
  name: PDCP agents Asset API
  slug: open-nuclei-asset-api
- collection_type: open
  name: PDCP agents assets API
  slug: open-nuclei-assets-api
- collection_type: open
  name: PDCP agents automations API
  slug: open-nuclei-automations-api
- collection_type: open
  name: PDCP agents billing API
  slug: open-nuclei-billing-api
- collection_type: open
  name: PDCP agents chaos API
  slug: open-nuclei-chaos-api
- collection_type: open
  name: PDCP agents configurations API
  slug: open-nuclei-configurations-api
- collection_type: open
  name: PDCP agents deprecated API
  slug: open-nuclei-deprecated-api
- collection_type: open
  name: PDCP agents domains API
  slug: open-nuclei-domains-api
- collection_type: open
  name: PDCP agents elog API
  slug: open-nuclei-elog-api
- collection_type: open
  name: PDCP agents enumeration API
  slug: open-nuclei-enumeration-api
- collection_type: open
  name: PDCP agents enumerations API
  slug: open-nuclei-enumerations-api
- collection_type: open
  name: PDCP agents export API
  slug: open-nuclei-export-api
- collection_type: open
  name: PDCP agents history API
  slug: open-nuclei-history-api
- collection_type: open
  name: PDCP agents internal API
  slug: open-nuclei-internal-api
- collection_type: open
  name: PDCP agents Leaks API
  slug: open-nuclei-leaks-api
- collection_type: open
  name: PDCP agents oauth API
  slug: open-nuclei-oauth-api
- collection_type: open
  name: PDCP agents Payment API
  slug: open-nuclei-payment-api
- collection_type: open
  name: PDCP agents results API
  slug: open-nuclei-results-api
- collection_type: open
  name: PDCP agents retests API
  slug: open-nuclei-retests-api
- collection_type: open
  name: PDCP agents scan API
  slug: open-nuclei-scan-api
- collection_type: open
  name: PDCP agents scan_log API
  slug: open-nuclei-scan-log-api
- collection_type: open
  name: PDCP agents Scans API
  slug: open-nuclei-scans-api
- collection_type: open
  name: PDCP agents stats API
  slug: open-nuclei-stats-api
- collection_type: open
  name: PDCP agents tasks API
  slug: open-nuclei-tasks-api
- collection_type: open
  name: PDCP agents Team API
  slug: open-nuclei-team-api
- collection_type: open
  name: PDCP agents Template API
  slug: open-nuclei-template-api
- collection_type: open
  name: PDCP agents template/v2 API
  slug: open-nuclei-template-v2-api
- collection_type: open
  name: PDCP agents templates API
  slug: open-nuclei-templates-api
- collection_type: open
  name: PDCP agents usage API
  slug: open-nuclei-usage-api
- collection_type: open
  name: PDCP agents User API
  slug: open-nuclei-user-api
- collection_type: open
  name: PDCP agents users API
  slug: open-nuclei-users-api
- collection_type: open
  name: PDCP agents vuln API
  slug: open-nuclei-vuln-api
- collection_type: open
  name: PDCP agents Vulnerability API
  slug: open-nuclei-vulnerability-api
- collection_type: open
  name: PDCP agents Vulns API
  slug: open-nuclei-vulns-api
- collection_type: open
  name: PDCP API
  slug: open-nuclei
common:
- group: design
  href: https://artifacts.apis.io/nuclei/rules/nuclei-rules.yml
  title: ''
  type: Spectral
  url: rules/nuclei-rules.yml
- group: design
  href: https://artifacts.apis.io/nuclei/json-ld/nuclei-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuclei-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuclei/vocabulary/nuclei-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuclei-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nuclei/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nuclei/asyncapi/nuclei-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nuclei-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nuclei/data-model/nuclei-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuclei-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.projectdiscovery.io/
- group: auth
  href: https://artifacts.apis.io/nuclei/security/nuclei-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nuclei-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nuclei/errors/nuclei-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nuclei-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nuclei/conformance/nuclei-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuclei-conformance.yml
- group: other
  href: https://artifacts.apis.io/nuclei/overlays/nuclei-internal-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nuclei-internal-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nuclei/llms/nuclei-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuclei-llms.txt
- group: other
  href: https://artifacts.apis.io/nuclei/a2a/nuclei-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nuclei-a2a.yml
- group: agent
  href: https://artifacts.apis.io/nuclei/mcp/nuclei-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nuclei-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nuclei/well-known/nuclei-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuclei-well-known.yml
- group: other
  href: https://artifacts.apis.io/nuclei/hosts/nuclei-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuclei-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuclei/vendors/nuclei-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuclei-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://projectdiscovery.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://projectdiscovery.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://projectdiscovery.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.projectdiscovery.io/quickstart/index
- group: commercial
  href: https://artifacts.apis.io/nuclei/plans/nuclei-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuclei-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nuclei/rate-limits/nuclei-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuclei-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuclei/finops/nuclei-finops.yml
  title: ''
  type: FinOps
  url: finops/nuclei-finops.yml
- group: other
  href: https://artifacts.apis.io/nuclei/capabilities/nuclei-capability-edges.yml
  title: Nuclei Business Capability Map
  type: CapabilityMap
  url: capabilities/nuclei-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/projectdiscovery/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/projectdiscovery/nuclei/blob/dev/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/projectdiscovery/nuclei/blob/dev/LICENSE
- group: agent
  href: https://artifacts.apis.io/nuclei/agentic-access/nuclei-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuclei-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/security/nuclei-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nuclei-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/security/nuclei-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nuclei-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/security/nuclei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuclei-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nuclei/authentication/nuclei-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuclei-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nuclei.projectdiscovery.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.projectdiscovery.io/tools/nuclei/overview
- group: docs
  title: ''
  type: Reference
  url: https://docs.projectdiscovery.io/api-reference/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/projectdiscovery
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/projectdiscovery/nuclei
- group: other
  title: ''
  type: Templates
  url: https://github.com/projectdiscovery/nuclei-templates
- group: other
  title: ''
  type: Cloud
  url: https://cloud.projectdiscovery.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.projectdiscovery.io/rss/
created: '2026-03-25'
description: Nuclei is an open source vulnerability scanner from ProjectDiscovery that uses YAML-based templates to find security issues in APIs, web apps, and infrastructure. It supports multiple protocols (HTTP, DNS, TCP, file), parallel scanning, CI/CD integration, and ships with thousands of community-contributed templates. The ProjectDiscovery Cloud Platform exposes a REST API for managing templates, scans, vulnerabilities, leaks, asset discovery, exports, and more.
finops:
- has_sources: false
  method: generated
  name: Nuclei Finops
  primary_unit: request
  service_category: API
  slug: nuclei-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuclei.png
json_schemas:
- name: ActivityEvent
  property_count: 15
  slug: nuclei-activity-event
- name: AgentItem
  property_count: 15
  slug: nuclei-agent-item
- name: Agents
  property_count: 0
  slug: nuclei-agents
- name: AssetCategory
  property_count: 3
  slug: nuclei-asset-category
- name: AssetFilters
  property_count: 22
  slug: nuclei-asset-filters
- name: AssetPolicy
  property_count: 12
  slug: nuclei-asset-policy
- name: AssetPolicySuggestionsResponse
  property_count: 3
  slug: nuclei-asset-policy-suggestions-response
- name: AutomationScanData
  property_count: 21
  slug: nuclei-automation-scan-data
- name: CombolistExposureCount
  property_count: 1
  slug: nuclei-combolist-exposure-count
- name: ConfigResponse
  property_count: 9
  slug: nuclei-config-response
- name: ConfigTypeEnum
  property_count: 0
  slug: nuclei-config-type-enum
- name: ContributorSummary
  property_count: 5
  slug: nuclei-contributor-summary
- name: CoverageStats
  property_count: 4
  slug: nuclei-coverage-stats
- name: CustomersCount
  property_count: 1
  slug: nuclei-customers-count
- name: DomainVerificationRequest
  property_count: 7
  slug: nuclei-domain-verification-request
- name: DomainVerificationType
  property_count: 0
  slug: nuclei-domain-verification-type
- name: EnumerationConfig
  property_count: 10
  slug: nuclei-enumeration-config
- name: EnumerationHistoryDataResponse
  property_count: 10
  slug: nuclei-enumeration-history-data-response
- name: EnumerationIDTypes
  property_count: 1
  slug: nuclei-enumeration-idtypes
- name: ExportListItem
  property_count: 6
  slug: nuclei-export-list-item
- name: Facets
  property_count: 4
  slug: nuclei-facets
- name: FailedTemplateFileMetadataUpdate
  property_count: 4
  slug: nuclei-failed-template-file-metadata-update
- name: GithubTemplateListItem
  property_count: 7
  slug: nuclei-integration-list-items
- name: InvoiceItem
  property_count: 5
  slug: nuclei-invoice-item
- name: LeakCountryStats
  property_count: 2
  slug: nuclei-leak-country-stats
- name: LeaksEntity
  property_count: 15
  slug: nuclei-leaks-entity
- name: LeaksTimeline
  property_count: 3
  slug: nuclei-leaks-timeline
- name: LeaksUsersSampleData
  property_count: 5
  slug: nuclei-leaks-users-sample-data
- name: MisconfigurationResponse
  property_count: 9
  slug: nuclei-misconfiguration-response
- name: OAuthMetadata
  property_count: 1
  slug: nuclei-oauth-metadata
- name: OAuthStatus
  property_count: 0
  slug: nuclei-oauth-status
- name: PlanDefaultLimit
  property_count: 5
  slug: nuclei-plan-default-limit
- name: Product
  property_count: 27
  slug: nuclei-product
- name: ScanAssetListItem
  property_count: 3
  slug: nuclei-scan-asset-list-item-optional
- name: ScanAssetListItem
  property_count: 3
  slug: nuclei-scan-asset-list-item
- name: ScanConfig
  property_count: 17
  slug: nuclei-scan-config
- name: ScanConfigUpdateItem
  property_count: 15
  slug: nuclei-scan-config-update-item
- name: ScanLogResp
  property_count: 8
  slug: nuclei-scan-log-resp
- name: StatisticsResponse
  property_count: 3
  slug: nuclei-statistics-response
- name: StripePriceItem
  property_count: 6
  slug: nuclei-stripe-price-item
- name: TemplateData
  property_count: 31
  slug: nuclei-template-data
- name: TemplateFileMetadata
  property_count: 4
  slug: nuclei-template-file-metadata
- name: TemplateStats
  property_count: 10
  slug: nuclei-template-stats
- name: TemplateValidationError
  property_count: 6
  slug: nuclei-template-validation-error
- name: TemplateWorkflowRejection
  property_count: 3
  slug: nuclei-template-workflow-rejection
- name: TimeRangeQueryParameter
  property_count: 0
  slug: nuclei-time-range-query-parameter
- name: UsedUrlsCount
  property_count: 2
  slug: nuclei-used-urls-count
- name: UserAuditLogItems
  property_count: 8
  slug: nuclei-user-audit-log-items
- name: VulnTimelineResponse
  property_count: 7
  slug: nuclei-vuln-timeline-response
- name: VulnerabilityHistoryDetail
  property_count: 0
  slug: nuclei-vulnerability-history-detail
- name: Vulnerability
  property_count: 80
  slug: nuclei-vulnerability
jsonld:
- class_count: 120
  name: Nuclei Context
  property_count: 456
  slug: nuclei-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.projectdiscovery.io over HTTP; 32 tools listed.
  name: Nuclei MCP Server
  slug: nuclei
modified: '2026-05-19'
name: Nuclei
nav: Providers
network: true
overview: 'Nuclei publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Agents API, Asset API, Assets API, and 34 more. Tagged areas include Security Testing, Testing, Vulnerability Scanning, DAST, and Open Source.


  The Nuclei catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nuclei''s developer surface includes pricing, getting-started guide, authentication, documentation, engineering blog, and 36 more developer resources.'
plans:
- name: Nuclei Plans Pricing
  plan_count: 3
  slug: nuclei-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Nuclei Rate Limits
  slug: nuclei-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Nuclei API Rules
  rule_count: 57
  severity_counts:
    error: 37
    hint: 0
    info: 10
    warn: 10
  slug: nuclei-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: base
      contribution: 1.45
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 50.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.29
  coverage:
    artifact_dirs: 37
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 65.0
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 97.2
      derived: 0
      marker_coverage: 2.8
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/nuclei/nuclei-2026-06-20T190508.png
security:
- kind: authentication
  name: Nuclei Authentication
  slug: nuclei-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nuclei Domain Security
  slug: nuclei-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nuclei Vulnerability Disclosure
  slug: nuclei-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nuclei Trust Center
  slug: nuclei-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: nuclei-create-and-share-template
  slug: nuclei-create-and-share-template
  url: https://artifacts.apis.io/nuclei/skills/nuclei-create-and-share-template.md
- name: nuclei-create-and-stop-scan
  slug: nuclei-create-and-stop-scan
  url: https://artifacts.apis.io/nuclei/skills/nuclei-create-and-stop-scan.md
- name: nuclei-update-task-chunk-status
  slug: nuclei-update-task-chunk-status
  url: https://artifacts.apis.io/nuclei/skills/nuclei-update-task-chunk-status.md
- name: nuclei-upload-asset
  slug: nuclei-upload-asset
  url: https://artifacts.apis.io/nuclei/skills/nuclei-upload-asset.md
slug: nuclei
tags:
- Security Testing
- Testing
- Vulnerability Scanning
- DAST
- Open Source
- Vulnerability Management
website: https://nuclei.projectdiscovery.io
---
