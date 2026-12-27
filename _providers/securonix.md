---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 47.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The documented SNYPR / Unified Defense SIEM web-service surface reached at /ws on the tenant host — token generation and validation, incident management and actions, activity, asset, geolocation, list
  name: Securonix Web Services (SNYPR REST API)
  slug: securonix-web-services-snypr-rest-api
- description: Asynchronous search microservice over the Securonix data lake — trigger a Spotter or SQL query, poll its execution status, page results, and cancel a running query. Bearer JWT via the snypr-service-ga
  name: Securonix Spotter API
  slug: securonix-spotter-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Adversaries API from Securonix — 3 operation(s) for adversaries.
  name: Securonix Adversaries API
  slug: securonix-adversaries-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Assets API from Securonix — 3 operation(s) for assets.
  name: Securonix Assets API
  slug: securonix-assets-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Attachments (Files) API from Securonix — 2 operation(s) for attachments (files).
  name: Securonix Attachments (Files) API
  slug: securonix-attachments-files-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Attack Pattern API from Securonix — 3 operation(s) for attack pattern.
  name: Securonix Attack Pattern API
  slug: securonix-attack-pattern-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Authentication API from Securonix — 2 operation(s) for authentication.
  name: Securonix Authentication API
  slug: securonix-authentication-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Basic Search API from Securonix — 3 operation(s) for basic search.
  name: Securonix Basic Search API
  slug: securonix-basic-search-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Campaign API from Securonix — 3 operation(s) for campaign.
  name: Securonix Campaign API
  slug: securonix-campaign-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Connectors API from Securonix — 2 operation(s) for connectors.
  name: Securonix Connectors API
  slug: securonix-connectors-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Course of Action API from Securonix — 3 operation(s) for course of action.
  name: Securonix Course of Action API
  slug: securonix-course-of-action-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/Datasource_Onboarding/1.0.0
  baseurl_source: contract
  description: Config Datasource Controller
  name: Securonix Datasource Management API
  slug: securonix-datasource-management-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/Device_Monitoring/1.0.0
  baseurl_source: contract
  description: List of monitored devices and metadata.
  name: Securonix Device Monitoring API
  slug: securonix-device-monitoring-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Events API from Securonix — 3 operation(s) for events.
  name: Securonix Events API
  slug: securonix-events-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Exploit Target API from Securonix — 3 operation(s) for exploit target.
  name: Securonix Exploit Target API
  slug: securonix-exploit-target-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Identity API from Securonix — 3 operation(s) for identity.
  name: Securonix Identity API
  slug: securonix-identity-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Incident API from Securonix — 3 operation(s) for incident.
  name: Securonix Incident API
  slug: securonix-incident-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Indicators API from Securonix — 3 operation(s) for indicators.
  name: Securonix Indicators API
  slug: securonix-indicators-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Infrastructure API from Securonix — 3 operation(s) for infrastructure.
  name: Securonix Infrastructure API
  slug: securonix-infrastructure-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Intrusion Set API from Securonix — 3 operation(s) for intrusion set.
  name: Securonix Intrusion Set API
  slug: securonix-intrusion-set-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Investigations API from Securonix — 2 operation(s) for investigations.
  name: Securonix Investigations API
  slug: securonix-investigations-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/Datasource_Onboarding/1.0.0
  baseurl_source: contract
  description: Manage Datasource Jobs Controller
  name: Securonix Job Management API
  slug: securonix-job-management-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Malware API from Securonix — 3 operation(s) for malware.
  name: Securonix Malware API
  slug: securonix-malware-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Notes API from Securonix — 3 operation(s) for notes.
  name: Securonix Notes API
  slug: securonix-notes-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Attribute Sources API from Securonix — 1 operation(s) for object attribute sources.
  name: Securonix Object Attribute Sources API
  slug: securonix-object-attribute-sources-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Attributes API from Securonix — 3 operation(s) for object attributes.
  name: Securonix Object Attributes API
  slug: securonix-object-attributes-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Comments API from Securonix — 3 operation(s) for object comments.
  name: Securonix Object Comments API
  slug: securonix-object-comments-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Relation Counts API from Securonix — 1 operation(s) for object relation counts.
  name: Securonix Object Relation Counts API
  slug: securonix-object-relation-counts-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Relationship Attributes API from Securonix — 2 operation(s) for object relationship attributes.
  name: Securonix Object Relationship Attributes API
  slug: securonix-object-relationship-attributes-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Relationship Comments API from Securonix — 2 operation(s) for object relationship comments.
  name: Securonix Object Relationship Comments API
  slug: securonix-object-relationship-comments-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Relationships API from Securonix — 2 operation(s) for object relationships.
  name: Securonix Object Relationships API
  slug: securonix-object-relationships-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Sources API from Securonix — 2 operation(s) for object sources.
  name: Securonix Object Sources API
  slug: securonix-object-sources-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Summary API from Securonix — 1 operation(s) for object summary.
  name: Securonix Object Summary API
  slug: securonix-object-summary-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Tags API from Securonix — 2 operation(s) for object tags.
  name: Securonix Object Tags API
  slug: securonix-object-tags-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Object Watchlist API from Securonix — 3 operation(s) for object watchlist.
  name: Securonix Object Watchlist API
  slug: securonix-object-watchlist-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/Datasource_Onboarding/1.0.0
  baseurl_source: contract
  description: Config Resource Parser Controller
  name: Securonix Parser Management API
  slug: securonix-parser-management-api
- baseURL: https://policymanagement.api.securonix.net
  baseurl_source: declared
  description: The Policy Management API allows users to configure policies in the Unified Defense SIEM platform (UDS).
  name: Securonix Policy Management API
  slug: securonix-policy-management-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Report API from Securonix — 3 operation(s) for report.
  name: Securonix Report API
  slug: securonix-report-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Search API from Securonix — 2 operation(s) for search.
  name: Securonix Search API
  slug: securonix-search-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Signatures API from Securonix — 3 operation(s) for signatures.
  name: Securonix Signatures API
  slug: securonix-signatures-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Sources API from Securonix — 2 operation(s) for sources.
  name: Securonix Sources API
  slug: securonix-sources-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Spearphish Events API from Securonix — 3 operation(s) for spearphish events.
  name: Securonix Spearphish Events API
  slug: securonix-spearphish-events-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/Datasource_Onboarding/1.0.0
  baseurl_source: contract
  description: Health Check Controller
  name: Securonix Supporting API
  slug: securonix-supporting-api-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The System API from Securonix — 2 operation(s) for system.
  name: Securonix System API
  slug: securonix-system-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Tags API from Securonix — 2 operation(s) for tags.
  name: Securonix Tags API
  slug: securonix-tags-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Tasks API from Securonix — 2 operation(s) for tasks.
  name: Securonix Tasks API
  slug: securonix-tasks-api
- baseURL: https://policymanagement.api.securonix.net
  baseurl_source: declared
  description: MITRE ATT&CK threat coverage analysis API for analyzing policy coverage across tactics and techniques.
  name: Securonix Threat Coverage API
  slug: securonix-threat-coverage-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The TLP API from Securonix — 3 operation(s) for tlp.
  name: Securonix TLP API
  slug: securonix-tlp-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Tool API from Securonix — 3 operation(s) for tool.
  name: Securonix Tool API
  slug: securonix-tool-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The TTP API from Securonix — 3 operation(s) for ttp.
  name: Securonix TTP API
  slug: securonix-ttp-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Vulnerability API from Securonix — 3 operation(s) for vulnerability.
  name: Securonix Vulnerability API
  slug: securonix-vulnerability-api
- baseURL: https://virtserver.swaggerhub.com/securonix-b7a/ThreatQ/1.0.0
  baseurl_source: contract
  description: The Whitelist Rules API from Securonix — 5 operation(s) for whitelist rules.
  name: Securonix Whitelist Rules API
  slug: securonix-whitelist-rules-api
artifact_total: 64
common:
- group: other
  href: https://artifacts.apis.io/securonix/capabilities/securonix-capability-edges.yml
  title: Securonix Business Capability Map
  type: CapabilityMap
  url: capabilities/securonix-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/securonix/overlays/securonix-policy-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/securonix-policy-management-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/securonix/overlays/securonix-datasource-onboarding-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/securonix-datasource-onboarding-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/securonix/overlays/securonix-device-monitoring-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/securonix-device-monitoring-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/securonix/overlays/securonix-threatq-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/securonix-threatq-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.securonix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.securonix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.securonix.com/r/content/rest-api-categories.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.securonix.com/r/content/developer-guide.htm
- group: company
  title: ''
  type: Blog
  url: https://www.securonix.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Securonix
- group: operate
  title: ''
  type: Support
  url: https://www.securonix.com/services/support-services/
- group: start
  title: ''
  type: SignUp
  url: https://connect.securonix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.securonix.com/securonix-end-user-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.securonix.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.securonix.com/gdpr-compliance/
- group: agent
  href: https://artifacts.apis.io/securonix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/securonix/authentication/securonix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/securonix-authentication.yml
- group: operate
  href: https://artifacts.apis.io/securonix/changelog/securonix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/securonix-changelog.yml
- group: design
  href: https://artifacts.apis.io/securonix/conformance/securonix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/securonix-conformance.yml
- group: design
  href: https://artifacts.apis.io/securonix/conventions/securonix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/securonix-conventions.yml
- group: design
  href: https://artifacts.apis.io/securonix/data-model/securonix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/securonix-data-model.yml
- group: auth
  href: https://artifacts.apis.io/securonix/security/securonix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securonix-domain-security.yml
- group: design
  href: https://artifacts.apis.io/securonix/errors/securonix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/securonix-problem-types.yml
- group: docs
  href: https://artifacts.apis.io/securonix/json-schema/securonix-connectorinfo.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/securonix-connectorinfo.schema.json
- group: agent
  href: https://artifacts.apis.io/securonix/llms/securonix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securonix-llms.txt
- group: design
  href: https://artifacts.apis.io/securonix/lifecycle/securonix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/securonix-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/securonix/mcp/securonix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/securonix-mcp.yml
- group: build
  href: https://artifacts.apis.io/securonix/packages/securonix-packages.yml
  title: ''
  type: Packages
  url: packages/securonix-packages.yml
- group: commercial
  href: https://artifacts.apis.io/securonix/plans/securonix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/securonix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/securonix/rate-limits/securonix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/securonix-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/securonix/mcp/securonix-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/securonix-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/securonix/well-known/securonix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/securonix-well-known.yml
- group: other
  href: https://artifacts.apis.io/securonix/privacy/securonix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/securonix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/securonix/compliance/securonix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/securonix-compliance.yml
created: '2026-08-26'
description: Securonix is a cybersecurity company whose Unified Defense SIEM platform combines security information and event management, user and entity behavior analytics (UEBA), security orchestration automation and response (SOAR), and — following the June 2025 acquisition of ThreatQuotient — the ThreatQ threat intelligence platform. The platform ingests activity data from hundreds of connectors, applies behavior analytics and MITRE ATT&CK-aligned detection policies, and drives incident workflows for security operations teams. Securonix publishes a Developer Guide covering token-based web services, a Spotter search API, and four OpenAPI 3.x definitions on SwaggerHub for Policy Management, Datasource Onboarding, Device Monitoring and ThreatQ.
image: https://www.securonix.com/wp-content/uploads/2025/09/securonix_logo_color_rgb.png
json_schemas:
- name: ConnectorInfo
  property_count: 13
  slug: securonix-connectorinfo.schema
layout: provider
mcp_servers:
- description: Remote MCP server at www.securonix.com requiring OAuth.
  name: Securonix MCP (www.securonix.com)
  slug: securonix-mcp-www-securonix-com
modified: '2026-08-26'
name: Securonix
nav: Providers
network: true
overview: 'Securonix publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Adversaries API, Assets API, Attachments (Files) API, and 49 more. Tagged areas include Security, SIEM, UEBA, SOAR, and Threat Intelligence.


  The Securonix catalog on APIs.io includes 1 Spectral governance ruleset.


  Securonix''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 28 more developer resources.'
plans:
- name: Securonix Plans Pricing
  plan_count: 0
  slug: securonix-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Securonix Rate Limits
  slug: securonix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Securonix API Rules
  rule_count: 62
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 27
  slug: securonix-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.91
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 59.9
    developer_ergonomics: 8.7
    discoverability: 73.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    conformance: derived
    contracts:
      callable: 96.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/securonix/securonix-2026-09-02T154728.png
security:
- kind: authentication
  name: Securonix Authentication
  slug: securonix-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Securonix Domain Security
  slug: securonix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: securonix-manage-detection-policies
  slug: securonix-manage-detection-policies
  url: https://artifacts.apis.io/securonix/skills/securonix-manage-detection-policies.md
- name: securonix-measure-mitre-attack-coverage
  slug: securonix-measure-mitre-attack-coverage
  url: https://artifacts.apis.io/securonix/skills/securonix-measure-mitre-attack-coverage.md
- name: securonix-monitor-device-ingestion-health
  slug: securonix-monitor-device-ingestion-health
  url: https://artifacts.apis.io/securonix/skills/securonix-monitor-device-ingestion-health.md
- name: securonix-onboard-a-data-source
  slug: securonix-onboard-a-data-source
  url: https://artifacts.apis.io/securonix/skills/securonix-onboard-a-data-source.md
- name: securonix-run-a-spotter-search
  slug: securonix-run-a-spotter-search
  url: https://artifacts.apis.io/securonix/skills/securonix-run-a-spotter-search.md
slug: securonix
tags:
- Security
- SIEM
- UEBA
- SOAR
- Threat Intelligence
- Security Analytics
- Cybersecurity
- Log Management
- Detection and Response
- MITRE ATT&CK
website: https://www.securonix.com/
---
