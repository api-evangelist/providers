---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Cisco Catalyst Center Agentic Access
  operation_count: 185
  slug: cisco-catalyst-center-agentic-access
  summary_line: 185 operations · 40 acting
api_count: 27
apis:
- description: 'First-party open-source Model Context Protocol server for Catalyst Center, published by Cisco under Apache-2.0 at cisco-en-programmability/catc-mcp-oss. It is self-hosted: the operator builds the Dock'
  name: Cisco Catalyst Center MCP Server
  slug: cisco-catalyst-center-mcp-server
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Services
  name: Cisco Catalyst Center AAA Services API
  slug: cisco-catalyst-center-aaa-services-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to application health score definitions.
  name: Cisco Catalyst Center Application Health Score Definitions API
  slug: cisco-catalyst-center-applicationhealthscoredefinitions-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs related to assurance events
  name: Cisco Catalyst Center Assurance Events API
  slug: cisco-catalyst-center-assuranceevents-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to retrieving information regarding assurance tasks
  name: Cisco Catalyst Center Assurance Tasks API
  slug: cisco-catalyst-center-assurancetasks-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Clients
  name: Cisco Catalyst Center Clients API
  slug: cisco-catalyst-center-clients-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Assurance Custom issue definition API documentation
  name: Cisco Catalyst Center Custom Issue Definitions API
  slug: cisco-catalyst-center-customissuedefinitions-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Services
  name: Cisco Catalyst Center DHCP Services API
  slug: cisco-catalyst-center-dhcp-services-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to deploy ICAP configurations without previewing the intents.
  name: Cisco Catalyst Center Direct Deploy API
  slug: cisco-catalyst-center-direct-deploy-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Services
  name: Cisco Catalyst Center DNS Services API
  slug: cisco-catalyst-center-dns-services-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to retrieving overall energy information for Catalyst Center Devices
  name: Cisco Catalyst Center Energy API
  slug: cisco-catalyst-center-energy-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The fabricSiteHealthSummaries API from Cisco Catalyst Center — 4 operation(s) for fabricsitehealthsummaries.
  name: Cisco Catalyst Center Fabric Site Health Summaries API
  slug: cisco-catalyst-center-fabricsitehealthsummaries-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The fabricSummary API from Cisco Catalyst Center — 1 operation(s) for fabricsummary.
  name: Cisco Catalyst Center Fabric Summary API
  slug: cisco-catalyst-center-fabricsummary-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The filterGroupAssociations API from Cisco Catalyst Center — 2 operation(s) for filtergroupassociations.
  name: Cisco Catalyst Center Filter Group Associations API
  slug: cisco-catalyst-center-filtergroupassociations-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Filter Group is a collection of predefined filters. When this Filter Group is associated with an entity, those filters are applied on that entity.This APIs under `filterGroups` section are used to cre
  name: Cisco Catalyst Center Filter Groups API
  slug: cisco-catalyst-center-filtergroups-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Intelligent Capture
  name: Cisco Catalyst Center Icap API
  slug: cisco-catalyst-center-icap-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The interfaceList API from Cisco Catalyst Center — 6 operation(s) for interfacelist.
  name: Cisco Catalyst Center Interface List API
  slug: cisco-catalyst-center-interfacelist-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Issues
  name: Cisco Catalyst Center Issues API
  slug: cisco-catalyst-center-issues-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Appx Network Applications
  name: Cisco Catalyst Center Network Applications API
  slug: cisco-catalyst-center-networkapplications-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to preview, approve, and cancel (discard) ICAP provisioning intents.
  name: Cisco Catalyst Center Preview Deploy API
  slug: cisco-catalyst-center-preview-deploy-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to retrieve the resources that were previewed or deployed.
  name: Cisco Catalyst Center Resource API
  slug: cisco-catalyst-center-resource-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The siteAnalytics API from Cisco Catalyst Center — 8 operation(s) for siteanalytics.
  name: Cisco Catalyst Center Site Analytics API
  slug: cisco-catalyst-center-siteanalytics-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to retrieving overall health information for Catalyst Center Sites
  name: Cisco Catalyst Center Site Health Summaries API
  slug: cisco-catalyst-center-sitehealthsummaries-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to check the status of ICAP deployment operation.
  name: Cisco Catalyst Center Status API
  slug: cisco-catalyst-center-status-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to system issue trigger definitions and health score definitions.
  name: Cisco Catalyst Center System Issue And Health Score Definitions API
  slug: cisco-catalyst-center-systemissueandhealthscoredefinitions-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to path traces for ThousandEyes test results
  name: Cisco Catalyst Center Thousand Eyes Path Trace API
  slug: cisco-catalyst-center-thousandeyespathtrace-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to ThousandEyes test results
  name: Cisco Catalyst Center Thousand Eyes Test Results API
  slug: cisco-catalyst-center-thousandeyestestresults-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The transitNetworkHealthSummaries API from Cisco Catalyst Center — 4 operation(s) for transitnetworkhealthsummaries.
  name: Cisco Catalyst Center Transit Network Health Summaries API
  slug: cisco-catalyst-center-transitnetworkhealthsummaries-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The virtualNetworkHealthSummaries API from Cisco Catalyst Center — 4 operation(s) for virtualnetworkhealthsummaries.
  name: Cisco Catalyst Center Virtual Network Health Summaries API
  slug: cisco-catalyst-center-virtualnetworkhealthsummaries-api
- baseURL: http://localhost:7001/v1/mcp
  baseurl_source: declared
  description: Operations related to Catalyst Center - Gets the Network Device details
  name: Cisco Catalyst Center Network Devices API
  slug: cisco-catalyst-center-network-devices-api
artifact_total: 148
asyncapis:
- description: ''
  name: Cisco Catalyst Center Webhooks
  slug: cisco-catalyst-center-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: commercial
  title: ''
  type: License
  url: https://github.com/cisco-en-programmability/catc-mcp-oss/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/capabilities/cisco-catalyst-center-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cisco-catalyst-center-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/security/cisco-catalyst-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-catalyst-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/security/cisco-catalyst-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-catalyst-center-domain-security.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/docs/catalyst-center/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/catalyst-center/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/catalyst-center/
- group: other
  title: ''
  type: Terraform
  url: https://github.com/CiscoDevNet/terraform-provider-catalystcenter
- group: start
  title: ''
  type: Sandbox
  url: https://developer.cisco.com/site/sandbox/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-center/packages/cisco-catalyst-center-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-catalyst-center-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-center/packages/cisco-catalyst-center-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-catalyst-center-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/well-known/cisco-catalyst-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-catalyst-center-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/well-known/cisco-catalyst-center-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-catalyst-center-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/mcp/cisco-catalyst-center-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-catalyst-center-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-center/mcp/cisco-catalyst-center-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-catalyst-center-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/llms/cisco-catalyst-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-catalyst-center-llms.txt
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/conformance/cisco-catalyst-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-catalyst-center-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustportal.cisco.com/c/r/ctp/trust-portal.html
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/security/cisco-catalyst-center-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-catalyst-center-trust-center.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/errors/cisco-catalyst-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-catalyst-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/lifecycle/cisco-catalyst-center-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-catalyst-center-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.cisco.com/docs/catalyst-center/versioning/
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-center/changelog/cisco-catalyst-center-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-catalyst-center-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.cisco.com/docs/catalyst-center/api-changelog/
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/authentication/cisco-catalyst-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-catalyst-center-authentication.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/conventions/cisco-catalyst-center-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-catalyst-center-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/asyncapi/cisco-catalyst-center-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-catalyst-center-webhooks.yml
- group: start
  href: https://artifacts.apis.io/cisco-catalyst-center/sandbox/cisco-catalyst-center-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-catalyst-center-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/data-model/cisco-catalyst-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-catalyst-center-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-catalyst-center/plans/cisco-catalyst-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-catalyst-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-center/rate-limits/cisco-catalyst-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-catalyst-center-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-aaaservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-aaaservices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-application-health-score-definitions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-application-health-score-definitions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-network-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-network-devices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-tasks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-tasks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-user-defined-issue-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-user-defined-issue-apis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-clients1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-clients1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-device-energy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-device-energy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-dhcpservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-dhcpservices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-dnsservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-dnsservices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-fabric-site-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-fabric-site-health-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-fabric-summary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-fabric-summary-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-filter-groups-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-filter-groups-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-icap-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-icap-apis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-icap-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-icap-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-interfaces-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-interfaces-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-issue-and-health-definitions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-issue-and-health-definitions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-issues-lifecycle-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-issues-lifecycle-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-issues-list-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-issues-list-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-network-applications-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-network-applications-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-site-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-site-health-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-site-kpi-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-site-kpi-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-sites-energy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-sites-energy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-thousand-eyes-path-viz-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-thousand-eyes-path-viz-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-thousand-eyes-test-results-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-thousand-eyes-test-results-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-transit-network-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-transit-network-health-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-virtual-network-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-virtual-network-health-summaries-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/catalyst-center/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://community.cisco.com/t5/cisco-catalyst-center/bd-p/discussions-dna-center
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/catalyst-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cisco-en-programmability
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cisco.com/site/us/en/products/networking/catalyst-center/index.html
- group: start
  title: ''
  type: SignUp
  url: https://id.cisco.com/signin/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cisco-en-programmability/catalyst-center-api-specs
- group: other
  title: ''
  type: Ansible
  url: https://galaxy.ansible.com/ui/repo/published/cisco/catalystcenter/
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/privacy/cisco-catalyst-center-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-catalyst-center-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-center/deprecation/cisco-catalyst-center-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cisco-catalyst-center-deprecation-policy.yml
created: '2026-08-19'
description: Cisco Catalyst Center, formerly DNA Center, is Cisco's intent-based networking controller for enterprise campus, branch and wireless networks. It covers network design and hierarchy, device discovery and provisioning, software image management, SD-Access fabric, policy, telemetry and Assurance analytics. Catalyst Center exposes a northbound REST Intent API under /dna/intent/api/v1 plus an Assurance data API under /dna/data/api/v1, authenticated with an X-Auth-Token bearer token obtained from a Basic-auth token endpoint. Cisco publishes 27 OpenAPI 3.0 documents for the Assurance surface in the cisco-en-programmability GitHub organization, a first-party open-source MCP server bundling 516 generated Catalyst Center API tools, Python and Go SDKs, Ansible collections and a Terraform provider. The controller is customer-deployed, so the API base URL is the customer's own appliance host; Cisco runs always-on DevNet sandboxes for anonymous evaluation.
finops:
- has_sources: true
  method: derived
  name: Cisco Catalyst Center Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-catalyst-center-finops
  template: true
image: https://www.cisco.com/c/dam/assets/swa/img/anchor-info/cisco-logo-riq.png
json_schemas:
- name: AAAServiceListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-aaaservice-list-response-model
- name: AAAServicesQueryRequest
  property_count: 4
  slug: cisco-catalyst-center-aaaservices-query-request
- name: AAAServicesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-aaaservices-summary-analytics-request
- name: AAAServicesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-aaaservices-top-nanalytics-request
- name: AAAServicesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-aaaservices-trend-analytics-request
- name: AAAServicesTrendAnalyticsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-aaaservices-trend-analytics-response-model
- name: ApplicationHealthScoreDefinitionListResponse
  property_count: 3
  slug: cisco-catalyst-center-application-health-score-definition-list-response
- name: ApplicationHealthScoreDefinitionListWithoutPaginationResponse
  property_count: 2
  slug: cisco-catalyst-center-application-health-score-definition-list-without-pagination-response
- name: ApplicationHealthScoreDefinitionRequest
  property_count: 26
  slug: cisco-catalyst-center-application-health-score-definition-request
- name: ApplicationHealthScoreDefinitionResponse
  property_count: 2
  slug: cisco-catalyst-center-application-health-score-definition-response
- name: ApplicationHealthScoreDefinition
  property_count: 26
  slug: cisco-catalyst-center-application-health-score-definition
- name: AppxCountIntegerResponse
  property_count: 2
  slug: cisco-catalyst-center-appx-count-integer-response
- name: AssuranceTaskInfo
  property_count: 2
  slug: cisco-catalyst-center-assurance-task-info
- name: AssuranceTasks
  property_count: 3
  slug: cisco-catalyst-center-assurance-tasks
- name: asyncInfoContainer
  property_count: 2
  slug: cisco-catalyst-center-async-info-container
- name: ClientDeviceEnergyQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-client-device-energy-query-request
- name: Count Integer Response
  property_count: 2
  slug: cisco-catalyst-center-count-integer-response
- name: Count Response
  property_count: 2
  slug: cisco-catalyst-center-count-response
- name: CustomIssueDefinitionDetail
  property_count: 12
  slug: cisco-catalyst-center-custom-issue-definition-detail
- name: CustomIssueDefinitionResponse
  property_count: 1
  slug: cisco-catalyst-center-custom-issue-definition-response
- name: CustomIssueDefinitionsResponse
  property_count: 3
  slug: cisco-catalyst-center-custom-issue-definitions-response
- name: DeviceDeploymentStatusListResponse
  property_count: 2
  slug: cisco-catalyst-center-device-deployment-status-list-response
- name: DeviceEnergySummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-device-energy-summary-analytics-request
- name: DeviceEnergyTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-device-energy-trend-analytics-request
- name: DHCPServiceListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dhcpservice-list-response-model
- name: DHCPServicesQueryRequest
  property_count: 4
  slug: cisco-catalyst-center-dhcpservices-query-request
- name: DHCPServicesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-dhcpservices-summary-analytics-request
- name: DHCPServicesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dhcpservices-top-nanalytics-request
- name: DHCPServicesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dhcpservices-trend-analytics-request
- name: DHCPServicesTrendAnalyticsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dhcpservices-trend-analytics-response-model
- name: DNSServiceListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dnsservice-list-response-model
- name: DNSServicesQueryRequest
  property_count: 4
  slug: cisco-catalyst-center-dnsservices-query-request
- name: DNSServicesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-dnsservices-summary-analytics-request
- name: DNSServicesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dnsservices-top-nanalytics-request
- name: DNSServicesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dnsservices-trend-analytics-request
- name: DNSServicesTrendAnalyticsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dnsservices-trend-analytics-response-model
- name: EventChildEventsResponse
  property_count: 2
  slug: cisco-catalyst-center-event-child-events-response
- name: EventDetailResponse
  property_count: 2
  slug: cisco-catalyst-center-event-detail-response
- name: EventListResponse
  property_count: 3
  slug: cisco-catalyst-center-event-list-response
- name: EventsCountRequest
  property_count: 4
  slug: cisco-catalyst-center-events-count-request
- name: EventsRequest
  property_count: 7
  slug: cisco-catalyst-center-events-request
- name: FabricSummaryResponse
  property_count: 2
  slug: cisco-catalyst-center-fabric-summary-response
- name: FilterGroupAssociationCreateRequest
  property_count: 4
  slug: cisco-catalyst-center-filter-group-association-create-request
- name: FilterGroupAssociationCreateResponse
  property_count: 1
  slug: cisco-catalyst-center-filter-group-association-create-response
- name: FilterGroupAssociationsResponse
  property_count: 2
  slug: cisco-catalyst-center-filter-group-associations-response
- name: FilterGroupCreateRequest
  property_count: 3
  slug: cisco-catalyst-center-filter-group-create-request
- name: FilterGroupCreateResponse
  property_count: 1
  slug: cisco-catalyst-center-filter-group-create-response
- name: FilterGroupListResponse
  property_count: 3
  slug: cisco-catalyst-center-filter-group-list-response
- name: FilterGroupResponse
  property_count: 2
  slug: cisco-catalyst-center-filter-group-response
- name: HealthScoreDefinitionListResponse
  property_count: 3
  slug: cisco-catalyst-center-health-score-definition-list-response
- name: HealthScoreDefinitionResponse
  property_count: 2
  slug: cisco-catalyst-center-health-score-definition-response
- name: HealthScoreDefinition
  property_count: 10
  slug: cisco-catalyst-center-health-score-definition
- name: IgnoreIssuesRequest
  property_count: 2
  slug: cisco-catalyst-center-ignore-issues-request
- name: inline_response_202_1
  property_count: 2
  slug: cisco-catalyst-center-inline-response-202-1
- name: inline_response_202_2
  property_count: 2
  slug: cisco-catalyst-center-inline-response-202-2
- name: inline_response_202
  property_count: 2
  slug: cisco-catalyst-center-inline-response-202
- name: Integer Response
  property_count: 2
  slug: cisco-catalyst-center-integer-response
- name: InterfaceTrendRequest
  property_count: 7
  slug: cisco-catalyst-center-interface-trend-request
- name: InterfaceTrendResponseList
  property_count: 2
  slug: cisco-catalyst-center-interface-trend-response-list
- name: InterfacesQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-interfaces-query-request
- name: InterfacesQueryResponse
  property_count: 3
  slug: cisco-catalyst-center-interfaces-query-response
- name: InterfacesResponse
  property_count: 3
  slug: cisco-catalyst-center-interfaces-response
- name: IssueTriggerDefinitionListResponse
  property_count: 3
  slug: cisco-catalyst-center-issue-trigger-definition-list-response
- name: IssueTriggerDefinition
  property_count: 14
  slug: cisco-catalyst-center-issue-trigger-definition
- name: IssuesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-issues-summary-analytics-request
- name: IssuesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-issues-top-nanalytics-request
- name: IssuesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-issues-trend-analytics-request
- name: NetworkApplicationClientsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-network-application-clients-response-model
- name: Count Integer Response
  property_count: 2
  slug: cisco-catalyst-center-network-application-count-integer-response
- name: NetworkApplicationSummaryResponse
  property_count: 3
  slug: cisco-catalyst-center-network-application-summary-response
- name: NetworkApplicationTrendResponse
  property_count: 3
  slug: cisco-catalyst-center-network-application-trend-response
- name: NetworkApplicationsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-network-applications-response-model
- name: NetworkDeviceEnergyQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-network-device-energy-query-request
- name: NetworkDeviceTrendRequest
  property_count: 8
  slug: cisco-catalyst-center-network-device-trend-request
- name: NetworkDevicesEnergyQueryResponse
  property_count: 3
  slug: cisco-catalyst-center-network-devices-energy-query-response
- name: NetworkDevicesQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-network-devices-query-request
- name: NetworkDevicesSummaryRequest
  property_count: 7
  slug: cisco-catalyst-center-network-devices-summary-request
- name: NetworkDevicesTopNAnalyticsResponse
  property_count: 3
  slug: cisco-catalyst-center-network-devices-top-nanalytics-response
- name: NetworkDevicesTopNRequest
  property_count: 8
  slug: cisco-catalyst-center-network-devices-top-nrequest
- name: NetworkDevicesTrendRequest
  property_count: 8
  slug: cisco-catalyst-center-network-devices-trend-request
- name: PacketCaptureDeployInfoList
  property_count: 0
  slug: cisco-catalyst-center-packet-capture-deploy-info-list
- name: PacketCaptureDeployedInfoListResponse
  property_count: 2
  slug: cisco-catalyst-center-packet-capture-deployed-info-list-response
- name: PreviewDeviceStatusDetailsListResponse
  property_count: 2
  slug: cisco-catalyst-center-preview-device-status-details-list-response
- name: PreviewListResponse
  property_count: 2
  slug: cisco-catalyst-center-preview-list-response
- name: SiteAnalyticsListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-site-analytics-list-response-model
- name: SiteAnalyticsQueryRequest
  property_count: 6
  slug: cisco-catalyst-center-site-analytics-query-request
- name: SiteAnalyticsSummaryRequest
  property_count: 4
  slug: cisco-catalyst-center-site-analytics-summary-request
- name: SiteAnalyticsTopNRequest
  property_count: 6
  slug: cisco-catalyst-center-site-analytics-top-nrequest
- name: SiteAnalyticsTrendRequest
  property_count: 6
  slug: cisco-catalyst-center-site-analytics-trend-request
- name: SiteAnalyticsTrendResponseModel
  property_count: 3
  slug: cisco-catalyst-center-site-analytics-trend-response-model
- name: siteHealthSummariesNoAggregatesWrapper
  property_count: 2
  slug: cisco-catalyst-center-site-health-summaries-no-aggregates-wrapper
- name: siteHealthSummaries
  property_count: 3
  slug: cisco-catalyst-center-site-health-summaries
- name: SiteHealthSummariesTrend
  property_count: 3
  slug: cisco-catalyst-center-site-health-summaries-trend
- name: SitesEnergyQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-sites-energy-query-request
- name: SitesSummaryAnalyticsRequest
  property_count: 4
  slug: cisco-catalyst-center-sites-summary-analytics-request
- name: Task Response
  property_count: 2
  slug: cisco-catalyst-center-task-response
- name: ThousandEyesPathTracesResponse
  property_count: 3
  slug: cisco-catalyst-center-thousand-eyes-path-traces-response
- name: ThousandEyesTestResultsResponse
  property_count: 3
  slug: cisco-catalyst-center-thousand-eyes-test-results-response
- name: ThousandEyesTestResultsTrendResponse
  property_count: 3
  slug: cisco-catalyst-center-thousand-eyes-test-results-trend-response
- name: TransitNetworkSummary
  property_count: 39
  slug: cisco-catalyst-center-transit-network-summary
- name: transitNetworkSummaryTrend
  property_count: 3
  slug: cisco-catalyst-center-transit-network-summary-trend
- name: TransitNetworksSummaries
  property_count: 3
  slug: cisco-catalyst-center-transit-networks-summaries
jsonld:
- class_count: 120
  name: Cisco Catalyst Center Context
  property_count: 287
  slug: cisco-catalyst-center-context
layout: provider
mcp_servers:
- description: MCP server; 516 tools listed.
  name: Cisco Catalyst Center MCP Server
  slug: catalyst-center
modified: '2026-08-19'
name: Cisco Catalyst Center
nav: Providers
network: true
overview: 'Cisco Catalyst Center publishes 27 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including AAA Services API, Application Health Score Definitions API, Assurance Events API, and 27 more. Tagged areas include Network Automation, Intent-Based Networking, Networking, Assurance, and Enterprise.


  The Cisco Catalyst Center catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cisco Catalyst Center''s developer surface includes developer portal, documentation, API reference, sandbox, changelog, authentication, getting-started guide, and 70 more developer resources.'
plans:
- name: Cisco Catalyst Center Plans Pricing
  plan_count: 0
  slug: cisco-catalyst-center-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Cisco Catalyst Center Rate Limits
  slug: cisco-catalyst-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Cisco Catalyst Center API Rules
  rule_count: 64
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 18
  slug: cisco-catalyst-center-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 18.4
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.34
  coverage:
    artifact_dirs: 41
    catalog_earned: 58.5
    catalog_earned_first_party: 8.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 70.2
    developer_ergonomics: 73.2
    discoverability: 78.3
    operational_transparency: 66.7
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 89.7
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-catalyst-center/cisco-catalyst-center-2026-09-02T145042.png
security:
- kind: authentication
  name: Cisco Catalyst Center Authentication
  slug: cisco-catalyst-center-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Cisco Catalyst Center Domain Security
  slug: cisco-catalyst-center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Catalyst Center Vulnerability Disclosure
  slug: cisco-catalyst-center-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco Catalyst Center Trust Center
  slug: cisco-catalyst-center-trust-center
  summary_line: FIPS 140-2
skill_count: 4
skills:
- name: Investigate wireless client experience
  slug: cisco-catalyst-center-client-experience-investigation
- name: Triage unhealthy network devices at a site
  slug: cisco-catalyst-center-device-health-triage
- name: Tune issue and health score definitions
  slug: cisco-catalyst-center-issue-definitions-tuning
- name: Report site, fabric and energy health across a hierarchy
  slug: cisco-catalyst-center-site-health-reporting
slug: cisco-catalyst-center
tags:
- Network Automation
- Intent-Based Networking
- Networking
- Assurance
- Enterprise
- Campus
- Wireless
- SD-Access
- Network Management
- Observability
- Telemetry
- MCP
- Agent-Native
- Cisco
website: https://www.cisco.com/
---
