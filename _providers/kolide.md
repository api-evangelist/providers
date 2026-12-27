---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Admin Users API from Kolide — 2 operation(s) for admin users.
  name: Kolide Admin Users API
  phrasing_intents:
  - id: getAdminUsers
    intent: List admin users
    question: Which admin users have access to the K2 console?
  - id: getAdminUsersById
    intent: Get an admin user
    question: What roles and details does a specific admin user have?
  phrasing_ops: 2
  slug: kolide-admin-users-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Audit Logs API from Kolide — 2 operation(s) for audit logs.
  name: Kolide Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log entries
    question: Who changed what in our fleet recently?
  - id: getAuditLogsById
    intent: Get one audit log entry
    question: What exactly happened in a particular audit log entry?
  phrasing_ops: 2
  slug: kolide-audit-logs-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Auth Logs API from Kolide — 2 operation(s) for auth logs.
  name: Kolide Auth Logs API
  phrasing_intents:
  - id: getAuthLogs
    intent: List authentication log sessions
    question: Which users signed in to the device fleet recently?
  - id: getAuthLogsById
    intent: Get one authentication log session
    question: What happened in a specific sign-in session?
  phrasing_ops: 2
  slug: kolide-auth-logs-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Checks API from Kolide — 5 operation(s) for checks.
  name: Kolide Checks API
  phrasing_intents:
  - id: getChecksByCheckIdResults
    intent: List results of a check
    question: How do I see the results of a check across my fleet?
  - id: getChecksByCheckIdConfigurations
    intent: Get a check's configuration
    question: What groups and platforms does a check target?
  - id: patchChecksByCheckIdConfigurations
    intent: Update a check's configuration
    question: Can I change which groups a check targets without replacing the whole config?
  - id: putChecksByCheckIdConfigurations
    intent: Replace a check's configuration
    question: How do I pause a check or change its blocking grace period?
  - id: postChecksByCheckIdRuns
    intent: Record an external check run
    question: How do I report a check result from an external script?
  - id: getChecks
    intent: List checks
    question: Which checks are configured in my fleet?
  - id: getChecksById
    intent: Get a check
    question: What does a particular check do and how is it configured?
  phrasing_ops: 7
  slug: kolide-checks-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Custom Check Drafts API from Kolide — 2 operation(s) for custom check drafts.
  name: Kolide Custom Check Drafts API
  phrasing_intents:
  - id: getCustomCheckDrafts
    intent: List custom check drafts
    question: Which custom check drafts have I saved but not published?
  - id: getCustomCheckDraftsById
    intent: Get a custom check draft
    question: What command and name does a particular custom check draft have?
  - id: deleteCustomCheckDraftsById
    intent: Delete a custom check draft
    question: How do I delete a custom check draft I no longer need?
  phrasing_ops: 3
  slug: kolide-custom-check-drafts-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Deprovisioned People API from Kolide — 1 operation(s) for deprovisioned people.
  name: Kolide Deprovisioned People API
  phrasing_intents:
  - id: getDeprovisionedPeople
    intent: List deprovisioned people
    question: Who has been deprovisioned from our account?
  phrasing_ops: 1
  slug: kolide-deprovisioned-people-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Device Groups API from Kolide — 5 operation(s) for device groups.
  name: Kolide Device Groups API
  phrasing_intents:
  - id: getDeviceGroupsByDeviceGroupIdDevices
    intent: List devices in a device group
    question: Which devices belong to a particular device group?
  - id: postDeviceGroupsByDeviceGroupIdMemberships
    intent: Add devices to a device group
    question: How do I add several devices to a device group at once?
  - id: deleteDeviceGroupsByDeviceGroupIdMembershipsById
    intent: Remove a device from a device group
    question: How do I take one device out of a device group?
  - id: getDeviceGroups
    intent: List device groups
    question: What device groups exist in my fleet?
  - id: getDeviceGroupsById
    intent: Get a device group
    question: What are the details of one device group?
  phrasing_ops: 5
  slug: kolide-device-groups-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Devices API from Kolide — 7 operation(s) for devices.
  name: Kolide Devices API
  phrasing_intents:
  - id: getDevicesByDeviceIdOpenIssues
    intent: List a device's open issues
    question: What issues are still open on a particular device?
  - id: patchDevicesByDeviceIdAuthenticationMode
    intent: Change a device's authentication mode
    question: Can I change a device's authentication mode without replacing it?
  - id: putDevicesByDeviceIdAuthenticationMode
    intent: Set a device's authentication mode
    question: How do I change which users can authenticate to a device?
  - id: deleteDevicesByDeviceIdRegistration
    intent: Delete a device's registration
    question: How do I unregister a device so its owner can't authenticate with it?
  - id: postDevicesByDeviceIdCheckRefreshes
    intent: Refresh a check on a device
    question: How do I force a device to re-run a specific check?
  - id: getDevicesByDeviceIdCheckResults
    intent: List a device's check results
    question: What did a device report back for each check?
  - id: getDevices
    intent: List devices
    question: Which devices are enrolled in Kolide?
  - id: getDevicesById
    intent: Get a device's details
    question: What information is stored about a specific device?
  phrasing_ops: 9
  slug: kolide-devices-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Exemption Requests API from Kolide — 2 operation(s) for exemption requests.
  name: Kolide Exemption Requests API
  phrasing_intents:
  - id: getExemptionRequests
    intent: List software exemption requests
    question: Which software exemption requests have been submitted?
  - id: getExemptionRequestsById
    intent: Get one exemption request
    question: What is the status of a specific exemption request?
  - id: patchExemptionRequestsById
    intent: Update an exemption request
    question: Can I change the status of an exemption request without resending it?
  - id: putExemptionRequestsById
    intent: Approve or deny an exemption request
    question: How do I approve an exemption request?
  phrasing_ops: 4
  slug: kolide-exemption-requests-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Issues API from Kolide — 2 operation(s) for issues.
  name: Kolide Issues API
  phrasing_intents:
  - id: getIssues
    intent: List device and policy issues
    question: Which devices have failed policy checks?
  - id: getIssuesById
    intent: Get one issue
    question: What does a specific issue report about a device?
  phrasing_ops: 2
  slug: kolide-issues-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Live Query Campaigns API from Kolide — 3 operation(s) for live query campaigns.
  name: Kolide Live Query Campaigns API
  phrasing_intents:
  - id: getLiveQueryCampaignsByLiveQueryCampaignIdQueryResults
    intent: List results of a live query campaign
    question: Which devices returned results from a live query campaign?
  - id: getLiveQueryCampaigns
    intent: List live query campaigns
    question: What live query campaigns have I run?
  - id: postLiveQueryCampaigns
    intent: Run a live query across devices
    question: How do I run a SQL query against all my Macs?
  - id: getLiveQueryCampaignsById
    intent: Get a live query campaign
    question: What SQL does a particular live query campaign run?
  - id: patchLiveQueryCampaignsById
    intent: Update a live query campaign
    question: Can I change just the SQL of a live query campaign?
  - id: putLiveQueryCampaignsById
    intent: Replace a live query campaign
    question: Can I overwrite a live query campaign's SQL and targets?
  - id: deleteLiveQueryCampaignsById
    intent: Delete a live query campaign
    question: How do I delete a live query campaign?
  phrasing_ops: 7
  slug: kolide-live-query-campaigns-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Packages API from Kolide — 2 operation(s) for packages.
  name: Kolide Packages API
  phrasing_intents:
  - id: getPackages
    intent: List packages
    question: Which packages are available to install on my devices?
  - id: getPackagesById
    intent: Get a package
    question: What details are stored for one package?
  phrasing_ops: 2
  slug: kolide-packages-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The People API from Kolide — 5 operation(s) for people.
  name: Kolide People API
  phrasing_intents:
  - id: getPeopleByPersonIdRegisteredDevices
    intent: List devices registered to a person
    question: Which devices are registered to a particular user?
  - id: getPeopleByPersonIdOpenIssues
    intent: List open issues for a person
    question: What open issues are assigned to a user?
  - id: getPeopleByPersonIdPersonGroups
    intent: List person groups a person belongs to
    question: Which person groups is a user a member of?
  - id: getPeople
    intent: List people
    question: Who are the people in the People directory?
  - id: getPeopleById
    intent: Get a person's profile
    question: What profile information is stored for a user?
  phrasing_ops: 5
  slug: kolide-people-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Person Groups API from Kolide — 3 operation(s) for person groups.
  name: Kolide Person Groups API
  phrasing_intents:
  - id: getPersonGroupsByPersonGroupIdPeople
    intent: List the people in a person group
    question: Who belongs to a particular person group?
  - id: getPersonGroups
    intent: List person groups
    question: What person groups exist in my account?
  - id: getPersonGroupsById
    intent: Get a person group
    question: What details are stored for one person group?
  phrasing_ops: 3
  slug: kolide-person-groups-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Registration Requests API from Kolide — 2 operation(s) for registration requests.
  name: Kolide Registration Requests API
  phrasing_intents:
  - id: getRegistrationRequests
    intent: List device registration requests
    question: Which devices have asked to register with the fleet?
  - id: getRegistrationRequestsById
    intent: Get one registration request
    question: What is the status of a specific registration request?
  - id: patchRegistrationRequestsById
    intent: Change a registration request's status
    question: Can I change a registration request's status without replacing it?
  - id: putRegistrationRequestsById
    intent: Approve or deny a registration request
    question: How do I approve a device registration request?
  phrasing_ops: 4
  slug: kolide-registration-requests-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Reporting API from Kolide — 6 operation(s) for reporting.
  name: Kolide Reporting API
  phrasing_intents:
  - id: getReportingTablesByTableNameTableRecords
    intent: List records of a reporting table
    question: What data rows are in a particular reporting table?
  - id: getReportingTables
    intent: List reporting tables
    question: Which reporting tables are available for queries?
  - id: getReportingTablesByName
    intent: Get a reporting table
    question: What columns and metadata does a specific reporting table have?
  - id: getReportingQueriesByQueryIdResults
    intent: List results of a report query
    question: What results did a saved report query return?
  - id: getReportingQueries
    intent: List report queries
    question: Which saved report queries exist in the reporting system?
  - id: getReportingQueriesById
    intent: Get a report query
    question: What columns and schedule does a specific report query use?
  phrasing_ops: 6
  slug: kolide-reporting-api
- baseURL: https://api.kolide.com
  baseurl_source: declared
  description: The Whoami API from Kolide — 1 operation(s) for whoami.
  name: Kolide Whoami API
  phrasing_intents:
  - id: getWhoami
    intent: Look up the organization behind the API key
    question: Which Kolide organization does my API key belong to?
  phrasing_ops: 1
  slug: kolide-whoami-api
artifact_total: 45
asyncapis:
- description: ''
  name: Kolide Events
  slug: kolide-events
collections:
- collection_type: open
  name: K2 Admin Users API
  slug: open-kolide-admin-users-api
- collection_type: open
  name: K2 Admin Users Audit Logs API
  slug: open-kolide-audit-logs-api
- collection_type: open
  name: K2 Admin Users Auth Logs API
  slug: open-kolide-auth-logs-api
- collection_type: open
  name: K2 Admin Users Checks API
  slug: open-kolide-checks-api
- collection_type: open
  name: K2 Admin Users Custom Check Drafts API
  slug: open-kolide-custom-check-drafts-api
- collection_type: open
  name: K2 Admin Users Deprovisioned People API
  slug: open-kolide-deprovisioned-people-api
- collection_type: open
  name: K2 Admin Users Device Groups API
  slug: open-kolide-device-groups-api
- collection_type: open
  name: K2 Admin Users Devices API
  slug: open-kolide-devices-api
- collection_type: open
  name: K2 Admin Users Exemption Requests API
  slug: open-kolide-exemption-requests-api
- collection_type: open
  name: K2 Admin Users Issues API
  slug: open-kolide-issues-api
- collection_type: open
  name: K2 Admin Users Live Query Campaigns API
  slug: open-kolide-live-query-campaigns-api
- collection_type: open
  name: K2 Admin Users Packages API
  slug: open-kolide-packages-api
- collection_type: open
  name: K2 Admin Users People API
  slug: open-kolide-people-api
- collection_type: open
  name: K2 Admin Users Person Groups API
  slug: open-kolide-person-groups-api
- collection_type: open
  name: K2 Admin Users Registration Requests API
  slug: open-kolide-registration-requests-api
- collection_type: open
  name: K2 Admin Users Reporting API
  slug: open-kolide-reporting-api
- collection_type: open
  name: K2 Admin Users Whoami API
  slug: open-kolide-whoami-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kolide/overview
- group: other
  href: https://artifacts.apis.io/kolide/capabilities/kolide-capability-edges.yml
  title: Kolide Business Capability Map
  type: CapabilityMap
  url: capabilities/kolide-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://kolide.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kolide.com/docs/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.kolide.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kolideapi.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kolide.com/docs/developers/usecases
- group: operate
  title: ''
  type: Support
  url: https://www.kolide.com/docs/about-kolide/support
- group: company
  title: ''
  type: Blog
  url: https://www.kolide.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kolide
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kolide.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.kolide.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kolide.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kolide.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/kolide/authentication/kolide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kolide-authentication.yml
- group: design
  href: https://artifacts.apis.io/kolide/conventions/kolide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kolide-conventions.yml
- group: design
  href: https://artifacts.apis.io/kolide/errors/kolide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kolide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kolide/data-model/kolide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kolide-data-model.yml
- group: design
  href: https://artifacts.apis.io/kolide/lifecycle/kolide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kolide-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.1password.com
- group: operate
  href: https://artifacts.apis.io/kolide/changelog/kolide-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kolide-changelog.yml
- group: design
  href: https://artifacts.apis.io/kolide/asyncapi/kolide-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/kolide-events.yml
- group: agent
  href: https://artifacts.apis.io/kolide/mcp/kolide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kolide-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kolide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/kolide/packages/kolide-packages.yml
  title: ''
  type: Packages
  url: packages/kolide-packages.yml
- group: agent
  href: https://artifacts.apis.io/kolide/well-known/kolide-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kolide-well-known.yml
- group: design
  href: https://artifacts.apis.io/kolide/conformance/kolide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kolide-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kolide/conformance/kolide-conformance.yml
  title: ''
  type: Compliance
  url: conformance/kolide-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kolide/security/kolide-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kolide-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kolide/security/kolide-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kolide-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kolide/security/kolide-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kolide-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kolide/security/kolide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kolide-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kolide/llms/kolide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kolide-llms.txt
- group: other
  href: https://artifacts.apis.io/kolide/overlays/kolide-k2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kolide-k2-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/kolide/terms/kolide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kolide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kolide/privacy/kolide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kolide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kolide/eligibility/kolide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kolide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kolide/data-license/kolide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kolide-data-license.yml
created: '2026-07-17'
description: 'Kolide is a device trust and endpoint security platform, now part of 1Password Extended Access Management. It enforces Zero Trust access by blocking non-compliant devices from authenticating into corporate applications through Okta, Google Workspace or Microsoft Entra, runs continuous security and compliance checks across Linux, macOS, Windows, iOS and Android endpoints, and maintains fleet-wide device inventory built on thousands of osquery-sourced data points. Its distinguishing philosophy is user-first remediation: rather than silently denying access, Kolide educates the end user about the specific problem on their device and guides them through fixing it themselves, cutting helpdesk load. The public developer surface is the K2 API at api.kolide.com — 65 REST operations across devices, people, groups, security checks, compliance issues, live osquery campaigns, approval queues, reporting tables and audit logs — published as OpenAPI 3.0 on dated version lines, with HMAC-signed
  webhooks, an OpenID Shared Signals Framework (CAEP) event stream, and a first-party MCP server.'
image: https://www.kolide.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at 127.0.0.1:8000; 59 tools listed.
  name: Kolide MCP Server
  slug: kolide
modified: '2026-07-19'
name: Kolide
nav: Providers
network: true
overview: 'Kolide publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Admin Users API, Audit Logs API, Auth Logs API, and 14 more. Tagged areas include Company, B2B, Security, Device Trust, and Endpoint Security.


  The Kolide catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kolide''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Kolide API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: kolide-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.51
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 57.7
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 58.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kolide/kolide-2026-07-25T224129.png
security:
- kind: authentication
  name: Kolide Authentication
  slug: kolide-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kolide Domain Security
  slug: kolide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kolide Vulnerability Disclosure
  slug: kolide-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Kolide Trust Center
  slug: kolide-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 4
skills:
- name: kolide-access-request-review
  slug: kolide-access-request-review
  url: https://artifacts.apis.io/kolide/skills/kolide-access-request-review.md
- name: kolide-device-compliance-triage
  slug: kolide-device-compliance-triage
  url: https://artifacts.apis.io/kolide/skills/kolide-device-compliance-triage.md
- name: kolide-event-subscription
  slug: kolide-event-subscription
  url: https://artifacts.apis.io/kolide/skills/kolide-event-subscription.md
- name: kolide-fleet-reporting
  slug: kolide-fleet-reporting
  url: https://artifacts.apis.io/kolide/skills/kolide-fleet-reporting.md
slug: kolide
tags:
- Company
- B2B
- Security
- Device Trust
- Endpoint Security
- Zero Trust
- Compliance
- Identity
- osquery
- Device Management
website: https://kolide.com
---
