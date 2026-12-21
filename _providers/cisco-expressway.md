---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Cisco Expressway Agentic Access
  operation_count: 47
  slug: cisco-expressway-agentic-access
  summary_line: 47 operations · 26 acting
api_count: 2
apis:
- description: 'SNMP-based monitoring and management interface for Cisco Expressway providing access to system metrics, alarms, and configuration data. Supports SNMP versions v2c and v3 for secure network management '
  name: Cisco Expressway SNMP API
  slug: cisco-expressway-snmp-api
- description: Legacy XML-based API for configuration and status retrieval on Cisco Expressway systems. Uses HTTP Basic Authentication over HTTPS for secure access to system configuration and management functions.
  name: Cisco Expressway XML API
  slug: cisco-expressway-xml-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: Administrator account management
  name: Cisco Expressway Admin Account API
  slug: cisco-expressway-admin-account-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: Active system alarms and warnings
  name: Cisco Expressway Alarms API
  slug: cisco-expressway-alarms-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: Active and historical call information
  name: Cisco Expressway Calls API
  slug: cisco-expressway-calls-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: DNS server configuration management
  name: Cisco Expressway DNS API
  slug: cisco-expressway-dns-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: Smart licensing status and usage
  name: Cisco Expressway Licensing API
  slug: cisco-expressway-licensing-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: NTP server configuration for time synchronization
  name: Cisco Expressway NTP API
  slug: cisco-expressway-ntp-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: Device registration status and details
  name: Cisco Expressway Registrations API
  slug: cisco-expressway-registrations-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: System resource utilization metrics
  name: Cisco Expressway Resource Usage API
  slug: cisco-expressway-resource-usage-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: Search rule configuration for call routing decisions
  name: Cisco Expressway Search Rules API
  slug: cisco-expressway-search-rules-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: SFTP configuration for system upgrades
  name: Cisco Expressway SFTP API
  slug: cisco-expressway-sftp-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: SIP protocol configuration
  name: Cisco Expressway SIP API
  slug: cisco-expressway-sip-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: System-level configuration and information
  name: Cisco Expressway System API
  slug: cisco-expressway-system-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: System overview and health information
  name: Cisco Expressway System Status API
  slug: cisco-expressway-system-status-api
- baseURL: https://expressway.example.com/api/provisioning
  baseurl_source: declared
  description: Pre-search transform configuration for alias modification
  name: Cisco Expressway Transforms API
  slug: cisco-expressway-transforms-api
- baseURL: snmp://expressway.example.com:161
  baseurl_source: declared
  description: System upgrade operations
  name: Cisco Expressway Upgrade API
  slug: cisco-expressway-upgrade-api
- baseURL: snmp://expressway.example.com:161
  baseurl_source: declared
  description: Zone configuration for call routing and firewall traversal
  name: Cisco Expressway Zones API
  slug: cisco-expressway-zones-api
arazzos:
- description: List active calls, active TURN relays, and recent call history for media diagnosis.
  name: Cisco Expressway Active Call Troubleshooting
  slug: cisco-expressway-active-call-troubleshooting-workflow
- description: Read resource usage, then list registrations and active calls to audit load.
  name: Cisco Expressway Capacity and Registrations Audit
  slug: cisco-expressway-capacity-registrations-audit-workflow
- description: Add a pre-search transform, confirm it, then add a search rule that uses the normalized alias.
  name: Cisco Expressway Create Dial Plan Transform
  slug: cisco-expressway-create-dial-plan-transform-workflow
- description: Create a DNS zone for endpoint discovery and a search rule that routes to it.
  name: Cisco Expressway Create DNS Zone Routing
  slug: cisco-expressway-create-dns-zone-routing-workflow
- description: Read smart licensing status and branch on registration to read resource usage.
  name: Cisco Expressway Licensing Compliance Check
  slug: cisco-expressway-licensing-compliance-check-workflow
- description: Create a neighbor zone and a search rule that routes matching calls to it.
  name: Cisco Expressway Onboard Neighbor Zone Routing
  slug: cisco-expressway-onboard-neighbor-zone-routing-workflow
- description: Read system status, active alarms, and resource usage to gate an upgrade.
  name: Cisco Expressway Pre-Upgrade Health Check
  slug: cisco-expressway-pre-upgrade-health-check-workflow
- description: Add a DNS server to an Expressway node and confirm it was applied.
  name: Cisco Expressway Provision DNS Server
  slug: cisco-expressway-provision-dns-server-workflow
- description: Add an NTP time source to an Expressway node and confirm it was applied.
  name: Cisco Expressway Provision NTP Server
  slug: cisco-expressway-provision-ntp-server-workflow
- description: Identify the node, then change an administrator account password.
  name: Cisco Expressway Rotate Admin Password
  slug: cisco-expressway-rotate-admin-password-workflow
- description: Create the matched server/client zones that form an Expressway-E to Expressway-C traversal.
  name: Cisco Expressway Set Up Firewall Traversal Pair
  slug: cisco-expressway-setup-traversal-pair-workflow
- description: Set SFTP details, trigger a software upgrade, then poll upgrade status.
  name: Cisco Expressway System Upgrade
  slug: cisco-expressway-system-upgrade-workflow
- description: Read current SIP configuration, apply changes, then confirm via system status.
  name: Cisco Expressway Update SIP Configuration
  slug: cisco-expressway-update-sip-configuration-workflow
- description: Read upgrade status, then read system status to confirm the running version.
  name: Cisco Expressway Upgrade Progress Monitor
  slug: cisco-expressway-upgrade-progress-monitor-workflow
- description: Inspect zone connectivity, active calls, and recent call history together.
  name: Cisco Expressway Zone Health Investigation
  slug: cisco-expressway-zone-health-investigation-workflow
artifact_total: 70
collections:
- collection_type: postman
  name: Cisco Expressway Configuration API
  slug: postman-cisco-expressway-configuration-api
- collection_type: postman
  name: Cisco Expressway Status API
  slug: postman-cisco-expressway-status-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account API
  slug: open-cisco-expressway-admin-account-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Alarms API
  slug: open-cisco-expressway-alarms-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Calls API
  slug: open-cisco-expressway-calls-api
- collection_type: open
  name: Cisco Expressway Configuration API
  slug: open-cisco-expressway-configuration-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account DNS API
  slug: open-cisco-expressway-dns-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Licensing API
  slug: open-cisco-expressway-licensing-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account NTP API
  slug: open-cisco-expressway-ntp-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Registrations API
  slug: open-cisco-expressway-registrations-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Resource Usage API
  slug: open-cisco-expressway-resource-usage-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Search Rules API
  slug: open-cisco-expressway-search-rules-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account SFTP API
  slug: open-cisco-expressway-sftp-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account SIP API
  slug: open-cisco-expressway-sip-api
- collection_type: open
  name: Cisco Expressway Status API
  slug: open-cisco-expressway-status-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account System API
  slug: open-cisco-expressway-system-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account System Status API
  slug: open-cisco-expressway-system-status-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Transforms API
  slug: open-cisco-expressway-transforms-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Upgrade API
  slug: open-cisco-expressway-upgrade-api
- collection_type: open
  name: Cisco Expressway Configuration Admin Account Zones API
  slug: open-cisco-expressway-zones-api
common:
- group: design
  href: https://artifacts.apis.io/cisco-expressway/rules/cisco-expressway-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-expressway-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/vocabulary/cisco-expressway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-expressway-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/data-model/cisco-expressway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-expressway-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/conventions/cisco-expressway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-expressway-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: design
  href: https://artifacts.apis.io/cisco-expressway/errors/cisco-expressway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-expressway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/conformance/cisco-expressway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-expressway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cisco-expressway/llms/cisco-expressway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-expressway-llms.txt
- group: auth
  href: https://artifacts.apis.io/cisco-expressway/well-known/cisco-expressway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-expressway-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-expressway/well-known/cisco-expressway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-expressway-well-known.yml
- group: other
  href: https://artifacts.apis.io/cisco-expressway/hosts/cisco-expressway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-expressway-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-expressway/vendors/cisco-expressway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-expressway-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-expressway/plans/cisco-expressway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-expressway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-expressway/rate-limits/cisco-expressway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-expressway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-expressway/finops/cisco-expressway-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-expressway-finops.yml
- group: other
  href: https://artifacts.apis.io/cisco-expressway/capabilities/cisco-expressway-capability-edges.yml
  title: Cisco Expressway Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-expressway-capability-edges.yml
- group: other
  title: Webex
  type: ParentCompany
  url: https://apis.io/providers/webex/
- group: agent
  href: https://artifacts.apis.io/cisco-expressway/agentic-access/cisco-expressway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-expressway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-expressway/security/cisco-expressway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-expressway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-expressway/security/cisco-expressway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-expressway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-expressway/authentication/cisco-expressway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-expressway-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cisco-expressway/overview
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-active-call-troubleshooting-workflow.yml
  title: Cisco Expressway Active Call Troubleshooting
  type: Arazzo
  url: arazzo/cisco-expressway-active-call-troubleshooting-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-capacity-registrations-audit-workflow.yml
  title: Cisco Expressway Capacity and Registrations Audit
  type: Arazzo
  url: arazzo/cisco-expressway-capacity-registrations-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-create-dial-plan-transform-workflow.yml
  title: Cisco Expressway Create Dial Plan Transform
  type: Arazzo
  url: arazzo/cisco-expressway-create-dial-plan-transform-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-create-dns-zone-routing-workflow.yml
  title: Cisco Expressway Create DNS Zone Routing
  type: Arazzo
  url: arazzo/cisco-expressway-create-dns-zone-routing-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-licensing-compliance-check-workflow.yml
  title: Cisco Expressway Licensing Compliance Check
  type: Arazzo
  url: arazzo/cisco-expressway-licensing-compliance-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-onboard-neighbor-zone-routing-workflow.yml
  title: Cisco Expressway Onboard Neighbor Zone Routing
  type: Arazzo
  url: arazzo/cisco-expressway-onboard-neighbor-zone-routing-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-pre-upgrade-health-check-workflow.yml
  title: Cisco Expressway Pre-Upgrade Health Check
  type: Arazzo
  url: arazzo/cisco-expressway-pre-upgrade-health-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-provision-dns-server-workflow.yml
  title: Cisco Expressway Provision DNS Server
  type: Arazzo
  url: arazzo/cisco-expressway-provision-dns-server-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-provision-ntp-server-workflow.yml
  title: Cisco Expressway Provision NTP Server
  type: Arazzo
  url: arazzo/cisco-expressway-provision-ntp-server-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-rotate-admin-password-workflow.yml
  title: Cisco Expressway Rotate Admin Password
  type: Arazzo
  url: arazzo/cisco-expressway-rotate-admin-password-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-setup-traversal-pair-workflow.yml
  title: Cisco Expressway Set Up Firewall Traversal Pair
  type: Arazzo
  url: arazzo/cisco-expressway-setup-traversal-pair-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-system-upgrade-workflow.yml
  title: Cisco Expressway System Upgrade
  type: Arazzo
  url: arazzo/cisco-expressway-system-upgrade-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-update-sip-configuration-workflow.yml
  title: Cisco Expressway Update SIP Configuration
  type: Arazzo
  url: arazzo/cisco-expressway-update-sip-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-upgrade-progress-monitor-workflow.yml
  title: Cisco Expressway Upgrade Progress Monitor
  type: Arazzo
  url: arazzo/cisco-expressway-upgrade-progress-monitor-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco-expressway/arazzo/cisco-expressway-zone-health-investigation-workflow.yml
  title: Cisco Expressway Zone Health Investigation
  type: Arazzo
  url: arazzo/cisco-expressway-zone-health-investigation-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cisco.com/c/en/us/support/unified-communications/expressway-series/products-programming-reference-guides-list.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cisco.com/c/en/us/support/unified-communications/expressway-series/products-installation-and-configuration-guides-list.html
- group: auth
  title: ''
  type: Authentication
  url: https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X14-2/rest-api/exwy_b_cisco-expressway-rest-api-summary-guide--x142/exwy_m_using-the-expressway-rest-api.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/collaboration
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cisco.com/c/en/us/support/web/cloud-status.html
- group: operate
  title: ''
  type: Support
  url: https://www.cisco.com/c/en/us/support/unified-communications/expressway-series/tsd-products-support-series-home.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: operate
  title: ''
  type: Community
  url: https://community.cisco.com/t5/devnet/ct-p/4409j-developer-home
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/c/en/us/products/unified-communications/expressway-series/index.html
- group: start
  title: ''
  type: Login
  url: https://developer.cisco.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.cisco.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cisco.com/c/en/us/support/unified-communications/expressway-series/products-release-notes-list.html
- group: other
  title: ''
  type: Downloads
  url: https://software.cisco.com/download/home/286282896
- group: other
  title: ''
  type: Compatibility
  url: https://www.cisco.com/c/en/us/support/unified-communications/expressway-series/products-device-support-tables-list.html
- group: design
  href: https://artifacts.apis.io/cisco-expressway/rules/cisco-expressway-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-expressway-rules.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-expressway/terms/cisco-expressway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-expressway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cisco-expressway/privacy/cisco-expressway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-expressway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cisco-expressway/eligibility/cisco-expressway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cisco-expressway-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cisco-expressway/ai-preferences/cisco-expressway-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cisco-expressway-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-expressway/data-license/cisco-expressway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-expressway-data-license.yml
created: '2024-01-01'
description: API definitions for Cisco Expressway, a session border controller and firewall traversal solution for Unified Communications that provides secure remote and mobile access for collaboration workloads including video, voice, content, and presence. Programmatic access spans a REST API for configuration (/api/provisioning), a REST API for status and observability (/api/status), an SNMP MIB for metrics, and a legacy XML API for systems still in transition.
finops:
- has_sources: true
  method: generated
  name: Cisco Expressway Finops
  primary_unit: ''
  service_category: Unified Communications
  slug: cisco-expressway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-expressway.png
json_schemas:
- name: Cisco Expressway Alarm
  property_count: 6
  slug: cisco-expressway-alarm
- name: Cisco Expressway Call
  property_count: 16
  slug: cisco-expressway-call
- name: Cisco Expressway Registration
  property_count: 7
  slug: cisco-expressway-registration
- name: Cisco Expressway Search Rule
  property_count: 11
  slug: cisco-expressway-search-rule
- name: Cisco Expressway System Status
  property_count: 12
  slug: cisco-expressway-system-status
- name: Cisco Expressway Pre-Search Transform
  property_count: 8
  slug: cisco-expressway-transform
- name: Cisco Expressway Zone
  property_count: 32
  slug: cisco-expressway-zone
jsonld:
- class_count: 0
  name: Cisco Expressway Context
  property_count: 53
  slug: cisco-expressway-context
layout: provider
modified: '2026-08-19'
name: Cisco Expressway
nav: Providers
network: true
overview: 'Cisco Expressway publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Admin Account API, Alarms API, Calls API, and 15 more. Tagged areas include Collaboration, Firewall Traversal, H.323, Session Border Controller, and SIP.


  The Cisco Expressway catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cisco Expressway''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, signup flow, and 53 more developer resources.'
plans:
- name: Cisco Expressway Plans Pricing
  plan_count: 1
  slug: cisco-expressway-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Cisco Expressway Rate Limits
  slug: cisco-expressway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cisco Expressway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cisco-expressway-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Cisco Expressway API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 3
  slug: cisco-expressway-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 56.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.24
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 57.0
    discoverability: 83.9
    operational_transparency: 47.6
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cisco-expressway/cisco-expressway-2026-06-20T174356.png
security:
- kind: authentication
  name: Cisco Expressway Authentication
  slug: cisco-expressway-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cisco Expressway Domain Security
  slug: cisco-expressway-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cisco Expressway Vulnerability Disclosure
  slug: cisco-expressway-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cisco-expressway
tags:
- Collaboration
- Firewall Traversal
- H.323
- Session Border Controller
- SIP
- Unified Communications
- Video Conferencing
website: https://www.cisco.com/c/en/us/products/unified-communications/expressway-series/index.html
---
