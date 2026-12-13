---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 225
  human_in_the_loop: 7
  name: Nfon Agentic Access
  operation_count: 496
  slug: nfon-agentic-access
  summary_line: 496 operations · 225 acting · 7 human-in-the-loop
api_count: 3
apis:
- baseURL: https://portal-api.nfon.net:8090/api
  baseurl_source: declared
  description: Legacy PBX configuration API (Basic Auth / API key) for viewing and modifying PBX-related configuration. Being deprecated in favour of the PBX Configuration API; maintained only for critical fixes. Pu
  name: NFON Service Portal API (legacy)
  slug: nfon-service-portal-api-legacy
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Accounts API from Nfon — 4 operation(s) for accounts.
  name: Nfon Accounts API
  slug: nfon-accounts-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The address API from Nfon — 1 operation(s) for address.
  name: Nfon Address API
  slug: nfon-address-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Everything about authentication
  name: Nfon Authentication API
  slug: nfon-authentication-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Blacklist profile management
  name: Nfon Blacklist Profiles API
  slug: nfon-blacklist-profiles-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: CLIP screened prefix management for SIPTrunk customers
  name: Nfon Clip Screened Prefixes API
  slug: nfon-clip-screened-prefixes-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Contract Types API from Nfon — 2 operation(s) for contract types.
  name: Nfon Contract Types API
  slug: nfon-contract-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Announcements API from Nfon — 2 operation(s) for customer announcements.
  name: Nfon Customer Announcements API
  slug: nfon-customer-announcements-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Conference API from Nfon — 4 operation(s) for customer conference.
  name: Nfon Customer Conference API
  slug: nfon-customer-conference-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Contracts API from Nfon — 2 operation(s) for customer contracts.
  name: Nfon Customer Contracts API
  slug: nfon-customer-contracts-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Device Types API from Nfon — 4 operation(s) for customer device types.
  name: Nfon Customer Device Types API
  slug: nfon-customer-device-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Devices API from Nfon — 20 operation(s) for customer devices.
  name: Nfon Customer Devices API
  slug: nfon-customer-devices-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer DIDs API from Nfon — 4 operation(s) for customer dids.
  name: Nfon Customer DIDs API
  slug: nfon-customer-dids-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Extensions API from Nfon — 38 operation(s) for customer extensions.
  name: Nfon Customer Extensions API
  slug: nfon-customer-extensions-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Frontdesk API from Nfon — 6 operation(s) for customer frontdesk.
  name: Nfon Customer Frontdesk API
  slug: nfon-customer-frontdesk-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Groups API from Nfon — 8 operation(s) for customer groups.
  name: Nfon Customer Groups API
  slug: nfon-customer-groups-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer IP Whitelist API from Nfon — 2 operation(s) for customer ip whitelist.
  name: Nfon Customer IP Whitelist API
  slug: nfon-customer-ip-whitelist-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer IVR API from Nfon — 11 operation(s) for customer ivr.
  name: Nfon Customer IVR API
  slug: nfon-customer-ivr-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Lync API from Nfon — 5 operation(s) for customer lync.
  name: Nfon Customer Lync API
  slug: nfon-customer-lync-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Phone Books API from Nfon — 5 operation(s) for customer phone books.
  name: Nfon Customer Phone Books API
  slug: nfon-customer-phone-books-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Queues API from Nfon — 12 operation(s) for customer queues.
  name: Nfon Customer Queues API
  slug: nfon-customer-queues-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Routers API from Nfon — 2 operation(s) for customer routers.
  name: Nfon Customer Routers API
  slug: nfon-customer-routers-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Sites API from Nfon — 3 operation(s) for customer sites.
  name: Nfon Customer Sites API
  slug: nfon-customer-sites-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Skills API from Nfon — 12 operation(s) for customer skills.
  name: Nfon Customer Skills API
  slug: nfon-customer-skills-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Speed Dials API from Nfon — 2 operation(s) for customer speed dials.
  name: Nfon Customer Speed Dials API
  slug: nfon-customer-speed-dials-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Targets API from Nfon — 29 operation(s) for customer targets.
  name: Nfon Customer Targets API
  slug: nfon-customer-targets-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Time Controls API from Nfon — 5 operation(s) for customer time controls.
  name: Nfon Customer Time Controls API
  slug: nfon-customer-time-controls-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Trunks API from Nfon — 4 operation(s) for customer trunks.
  name: Nfon Customer Trunks API
  slug: nfon-customer-trunks-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Voice Recording API from Nfon — 2 operation(s) for customer voice recording.
  name: Nfon Customer Voice Recording API
  slug: nfon-customer-voice-recording-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Customer management
  name: Nfon Customers API
  slug: nfon-customers-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Device IDs API from Nfon — 1 operation(s) for device ids.
  name: Nfon Device IDs API
  slug: nfon-device-ids-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Device Types API from Nfon — 4 operation(s) for device types.
  name: Nfon Device Types API
  slug: nfon-device-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Devices API from Nfon — 5 operation(s) for devices.
  name: Nfon Devices API
  slug: nfon-devices-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Direct Calls API from Nfon — 2 operation(s) for direct calls.
  name: Nfon Direct Calls API
  slug: nfon-direct-calls-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Bulk import and export operations
  name: Nfon Import Export API
  slug: nfon-import-export-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Integration Types API from Nfon — 2 operation(s) for integration types.
  name: Nfon Integration Types API
  slug: nfon-integration-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Unified license management operations
  name: Nfon Licenses API
  slug: nfon-licenses-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Operator management
  name: Nfon Operators API
  slug: nfon-operators-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: PBX group management
  name: Nfon PBX Groups API
  slug: nfon-pbx-groups-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Data for phone extensions
  name: Nfon phone extensions API
  slug: nfon-phone-extensions-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The queue-profiles API from Nfon — 5 operation(s) for queue-profiles.
  name: Nfon Queue Profiles API
  slug: nfon-queue-profiles-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Rating profile management
  name: Nfon Rating Profiles API
  slug: nfon-rating-profiles-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Call Records Management
  name: Nfon Records API
  slug: nfon-records-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Find references to identifiers (extensions and service codes)
  name: Nfon References API
  slug: nfon-references-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Manage SIP server infrastructure
  name: Nfon SIP Servers API
  slug: nfon-sip-servers-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Site management operations
  name: Nfon Sites API
  slug: nfon-sites-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Softswitch management
  name: Nfon Softswitches API
  slug: nfon-softswitches-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The System Integrators API from Nfon — 3 operation(s) for system integrators.
  name: Nfon System Integrators API
  slug: nfon-system-integrators-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Tenants API from Nfon — 9 operation(s) for tenants.
  name: Nfon Tenants API
  slug: nfon-tenants-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Timezones API from Nfon — 2 operation(s) for timezones.
  name: Nfon Timezones API
  slug: nfon-timezones-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Trial template operations
  name: Nfon Trial Templates API
  slug: nfon-trial-templates-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Trunk management operations
  name: Nfon Trunks API
  slug: nfon-trunks-api
artifact_total: 114
collections:
- collection_type: postman
  name: __Official Service Portal API Collection
  slug: postman-nfon-service-portal-api
- collection_type: open
  name: NFON Call History Accounts API
  slug: open-nfon-accounts-api
- collection_type: open
  name: NFON Call History Accounts address API
  slug: open-nfon-address-api
- collection_type: open
  name: NFON Call History Accounts authentication API
  slug: open-nfon-authentication-api
- collection_type: open
  name: NFON Call History Accounts Blacklist Profiles API
  slug: open-nfon-blacklist-profiles-api
- collection_type: open
  name: NFON Call History Accounts clip-screened-prefixes API
  slug: open-nfon-clip-screened-prefixes-api
- collection_type: open
  name: NFON Call History Accounts Contract Types API
  slug: open-nfon-contract-types-api
- collection_type: open
  name: NFON Call History Accounts Customer Announcements API
  slug: open-nfon-customer-announcements-api
- collection_type: open
  name: NFON Call History Accounts Customer Conference API
  slug: open-nfon-customer-conference-api
- collection_type: open
  name: NFON Call History Accounts Customer Contracts API
  slug: open-nfon-customer-contracts-api
- collection_type: open
  name: NFON Call History Accounts Customer Device Types API
  slug: open-nfon-customer-device-types-api
- collection_type: open
  name: NFON Call History Accounts Customer Devices API
  slug: open-nfon-customer-devices-api
- collection_type: open
  name: NFON Call History Accounts Customer DIDs API
  slug: open-nfon-customer-dids-api
- collection_type: open
  name: NFON Call History Accounts Customer Extensions API
  slug: open-nfon-customer-extensions-api
- collection_type: open
  name: NFON Call History Accounts Customer Frontdesk API
  slug: open-nfon-customer-frontdesk-api
- collection_type: open
  name: NFON Call History Accounts Customer Groups API
  slug: open-nfon-customer-groups-api
- collection_type: open
  name: NFON Call History Accounts Customer IP Whitelist API
  slug: open-nfon-customer-ip-whitelist-api
- collection_type: open
  name: NFON Call History Accounts Customer IVR API
  slug: open-nfon-customer-ivr-api
- collection_type: open
  name: NFON Call History Accounts Customer Lync API
  slug: open-nfon-customer-lync-api
- collection_type: open
  name: NFON Call History Accounts Customer Phone Books API
  slug: open-nfon-customer-phone-books-api
- collection_type: open
  name: NFON Call History Accounts Customer Queues API
  slug: open-nfon-customer-queues-api
- collection_type: open
  name: NFON Call History Accounts Customer Routers API
  slug: open-nfon-customer-routers-api
- collection_type: open
  name: NFON Call History Accounts Customer Sites API
  slug: open-nfon-customer-sites-api
- collection_type: open
  name: NFON Call History Accounts Customer Skills API
  slug: open-nfon-customer-skills-api
- collection_type: open
  name: NFON Call History Accounts Customer Speed Dials API
  slug: open-nfon-customer-speed-dials-api
- collection_type: open
  name: NFON Call History Accounts Customer Targets API
  slug: open-nfon-customer-targets-api
- collection_type: open
  name: NFON Call History Accounts Customer Time Controls API
  slug: open-nfon-customer-time-controls-api
- collection_type: open
  name: NFON Call History Accounts Customer Trunks API
  slug: open-nfon-customer-trunks-api
- collection_type: open
  name: NFON Call History Accounts Customer Voice Recording API
  slug: open-nfon-customer-voice-recording-api
- collection_type: open
  name: NFON Call History Accounts Customers API
  slug: open-nfon-customers-api
- collection_type: open
  name: NFON Call History Accounts Device IDs API
  slug: open-nfon-device-ids-api
- collection_type: open
  name: NFON Call History Accounts Device Types API
  slug: open-nfon-device-types-api
- collection_type: open
  name: NFON Call History Accounts Devices API
  slug: open-nfon-devices-api
- collection_type: open
  name: NFON Call History Accounts Direct Calls API
  slug: open-nfon-direct-calls-api
- collection_type: open
  name: NFON Call History Accounts import-export API
  slug: open-nfon-import-export-api
- collection_type: open
  name: NFON Call History Accounts Integration Types API
  slug: open-nfon-integration-types-api
- collection_type: open
  name: NFON Call History Accounts licenses API
  slug: open-nfon-licenses-api
- collection_type: open
  name: NFON Call History Accounts Operators API
  slug: open-nfon-operators-api
- collection_type: open
  name: NFON Call History Accounts PBX Groups API
  slug: open-nfon-pbx-groups-api
- collection_type: open
  name: NFON Call History Accounts phone extensions API
  slug: open-nfon-phone-extensions-api
- collection_type: open
  name: NFON Call History Accounts queue-profiles API
  slug: open-nfon-queue-profiles-api
- collection_type: open
  name: NFON Call History Accounts Rating Profiles API
  slug: open-nfon-rating-profiles-api
- collection_type: open
  name: NFON Call History Accounts records API
  slug: open-nfon-records-api
- collection_type: open
  name: NFON Call History Accounts references API
  slug: open-nfon-references-api
- collection_type: open
  name: NFON Call History Accounts SIP Servers API
  slug: open-nfon-sip-servers-api
- collection_type: open
  name: NFON Call History Accounts sites API
  slug: open-nfon-sites-api
- collection_type: open
  name: NFON Call History Accounts Softswitches API
  slug: open-nfon-softswitches-api
- collection_type: open
  name: NFON Call History Accounts System Integrators API
  slug: open-nfon-system-integrators-api
- collection_type: open
  name: NFON Call History Accounts Tenants API
  slug: open-nfon-tenants-api
- collection_type: open
  name: NFON Call History Accounts Timezones API
  slug: open-nfon-timezones-api
- collection_type: open
  name: NFON Call History Accounts trial-templates API
  slug: open-nfon-trial-templates-api
- collection_type: open
  name: NFON Call History Accounts trunks API
  slug: open-nfon-trunks-api
common:
- group: commercial
  href: https://artifacts.apis.io/nfon/plans/nfon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nfon-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nfon.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.nfon.com/
- group: other
  href: https://artifacts.apis.io/nfon/capabilities/nfon-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nfon-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nfon/security/nfon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nfon-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nfon/agentic-access/nfon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nfon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nfon/authentication/nfon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nfon-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nfon.com/en/integrations/api
- group: docs
  title: ''
  type: Documentation
  url: https://api.nfon.net/configuration/
- group: docs
  title: ''
  type: APIReference
  url: https://nfon-ag.github.io/CTI-API/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NFON-AG
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nfon.com
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/NFON-AG/PBX-Configuration-APIs/blob/main/api-gateway-migration-guide.md
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.nfon.com/en/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.nfon.com/en/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nfon.com/en/legal/gtc-sla/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nfon.com/en/legal/data-protection
- group: start
  title: ''
  type: Login
  url: https://start.cloudya.com/auth/login
- group: operate
  title: ''
  type: Support
  url: https://partners.nfon.com/
- group: build
  href: https://artifacts.apis.io/nfon/postman/nfon-service-portal-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/nfon-service-portal-api.postman_collection.json
- group: design
  href: https://artifacts.apis.io/nfon/errors/nfon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nfon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nfon/conformance/nfon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nfon-conformance.yml
- group: design
  href: https://artifacts.apis.io/nfon/lifecycle/nfon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nfon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nfon/conventions/nfon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nfon-conventions.yml
- group: design
  href: https://artifacts.apis.io/nfon/data-model/nfon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nfon-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nfon/mcp/nfon-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nfon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nfon/llms/nfon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nfon-llms.txt
- group: build
  href: https://artifacts.apis.io/nfon/packages/nfon-packages.yml
  title: ''
  type: Packages
  url: packages/nfon-packages.yml
- group: agent
  href: https://artifacts.apis.io/nfon/well-known/nfon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nfon-well-known.yml
- group: operate
  href: https://artifacts.apis.io/nfon/changelog/nfon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nfon-changelog.yml
- group: other
  href: https://artifacts.apis.io/nfon/overlays/nfon-pbx-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nfon-pbx-configuration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nfon/overlays/nfon-cti-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nfon-cti-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nfon/overlays/nfon-call-history-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nfon-call-history-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nfon/skills/nfon-cti-originate-and-cancel-call.md
  title: ''
  type: AgentSkill
  url: skills/nfon-cti-originate-and-cancel-call.md
- group: agent
  href: https://artifacts.apis.io/nfon/skills/nfon-call-history-retrieve-records.md
  title: ''
  type: AgentSkill
  url: skills/nfon-call-history-retrieve-records.md
- group: agent
  href: https://artifacts.apis.io/nfon/skills/nfon-pbx-provision-extension.md
  title: ''
  type: AgentSkill
  url: skills/nfon-pbx-provision-extension.md
- group: other
  href: https://artifacts.apis.io/nfon/privacy/nfon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nfon-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/nfon/deprecation/nfon-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/nfon-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/nfon/compliance/nfon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nfon-compliance.yml
created: '2026-07-17'
description: 'NFON AG is a European provider of cloud telephony and unified communications (UCaaS/CPaaS), headquartered in Munich and serving businesses across 15+ European countries. Its Cloudya cloud phone system and related products deliver business voice, video, contact centre and AI-assisted communication. For developers and integration partners, NFON publishes a set of RESTful JSON APIs hosted from the NFON-AG GitHub organisation: the flagship PBX Configuration API (OAuth 2.0, ~480 operations for provisioning tenants, extensions, devices, queues, groups, IVRs, phone books, licences and more — the successor to the legacy Service Portal API), the CTI API (server-to-server call control and Server-Sent-Event call/state streaming), and the Call History API offered under "Login with NFON" (OAuth 2.0 Authorization Code + PKCE) for retrieving, streaming and deleting call records with transcriptions and summaries. Use of the APIs is free of charge; access is provisioned by contacting integration@nfon.com.'
finops:
- has_sources: true
  method: derived
  name: Nfon Finops
  primary_unit: connection
  service_category: ''
  slug: nfon-finops
  template: false
image: https://a.storyblok.com/f/290788/2624x1428/c0ccf89b71/homepage-hero-home.png
layout: provider
modified: '2026-10-06'
name: Nfon
nav: Providers
network: true
overview: 'Nfon publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Service Portal API (legacy), Accounts API, Address API, and 49 more. Tagged areas include Company, Telecommunications, Cloud Telephony, UCaaS, and CPaaS.


  The Nfon catalog on APIs.io includes 1 Spectral governance ruleset.


  Nfon''s developer surface includes engineering blog, authentication, documentation, API reference, support, changelog, and 33 more developer resources.'
plans:
- name: Nfon Plans Pricing
  plan_count: 24
  slug: nfon-plans-pricing
- name: Nfon Price Estimates
  plan_count: 0
  slug: nfon-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Nfon API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 15
  slug: nfon-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 20.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.99
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 54.4
    developer_ergonomics: 47.1
    discoverability: 78.6
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 5.9
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nfon/nfon-2026-08-07T185227.png
security:
- kind: authentication
  name: Nfon Authentication
  slug: nfon-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Nfon Domain Security
  slug: nfon-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: Retrieve and stream NFON call history records
  slug: nfon-call-history-retrieve-records
- name: Originate and cancel a call with the NFON CTI API
  slug: nfon-cti-originate-and-cancel-call
- name: Provision a phone extension via the NFON PBX Configuration API
  slug: nfon-pbx-provision-extension
slug: nfon
tags:
- Company
- Telecommunications
- Cloud Telephony
- UCaaS
- CPaaS
- VoIP
- CTI
- Call History
- PBX
- Communications
- SIP
- Germany
website: https://www.nfon.com/
---
