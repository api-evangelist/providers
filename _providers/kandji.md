---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 10
  name: Iru Agentic Access
  operation_count: 122
  slug: kandji-agentic-access
  summary_line: 122 operations · 53 acting · 10 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted, tenant-scoped Model Context Protocol server that exposes the Iru Enterprise API surface as MCP tools for Claude Desktop, Cursor, OpenAI Codex and other MCP clients. Enabled per API token with '
  name: Iru MCP Server
  slug: iru-mcp-server
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Audit API from Iru — 1 operation(s) for audit.
  name: Iru Audit API
  phrasing_intents:
  - id: getApiV1AuditEvents
    intent: List audit log events
    question: Who changed what in Kandji recently?
  phrasing_ops: 1
  slug: kandji-audit-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Behavioral Detections API from Iru — 1 operation(s) for behavioral detections.
  name: Iru Behavioral Detections API
  phrasing_intents:
  - id: getApiV1BehavioralDetections
    intent: List behavioral detections
    question: Which behavioral detections were blocked on my devices?
  phrasing_ops: 1
  slug: kandji-behavioral-detections-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Blueprints API from Iru — 6 operation(s) for blueprints.
  name: Iru Blueprints API
  phrasing_intents:
  - id: getApiV1Blueprints
    intent: List device blueprints
    question: Which device blueprints exist in my Iru tenant?
  - id: postApiV1Blueprints
    intent: Create a device blueprint
    question: How do I create a new blueprint for device enrollment?
  - id: getApiV1BlueprintsByBlueprintIdOtaEnrollmentProfile
    intent: Get a blueprint's enrollment profile
    question: Where do I download the manual enrollment profile for a blueprint?
  - id: getApiV1BlueprintsTemplates
    intent: List blueprint templates
    question: What blueprint templates are available to start from?
  - id: patchApiV1BlueprintsByBlueprintId
    intent: Update a blueprint
    question: How do I rename a blueprint or change its enrollment code?
  - id: getApiV1BlueprintsByBlueprintId
    intent: Get a blueprint
    question: What are the details of one blueprint?
  - id: deleteApiV1BlueprintsByBlueprintId
    intent: Delete a blueprint
    question: What happens to devices when I delete a blueprint?
  - id: postApiV1BlueprintsByBlueprintIdAssignLibraryItem
    intent: Assign a library item to a blueprint
    question: How do I add a library item to a blueprint?
  phrasing_ops: 9
  slug: kandji-blueprints-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Devices API from Iru — 34 operation(s) for devices.
  name: Iru Devices API
  phrasing_intents:
  - id: postApiV1DevicesByDeviceIdActionEnablelostmode
    intent: Turn on lost mode on a device
    question: How do I put a lost device into lost mode with a custom message?
  - id: postApiV1DevicesByDeviceIdActionDisablelostmode
    intent: Turn off lost mode on a device
    question: How do I disable lost mode on a device remotely?
  - id: postApiV1DevicesByDeviceIdActionPlaylostmodesound
    intent: Play the lost mode sound
    question: How do I make a lost device play its sound so I can find it?
  - id: postApiV1DevicesByDeviceIdActionUpdatelocation
    intent: Update a device's location
    question: How do I refresh the location data on a device?
  - id: postApiV1DevicesByDeviceIdActionClearpasscode
    intent: Clear a device's passcode
    question: How do I remove the passcode from a lost iPhone or iPad?
  - id: getApiV1DevicesByDeviceId
    intent: Get a device's details
    question: What is the name, model and status of a specific device?
  - id: patchApiV1DevicesByDeviceId
    intent: Update a device's user, asset tag or blueprint
    question: How do I reassign a device to a different user?
  - id: deleteApiV1DevicesByDeviceId
    intent: Delete a device
    question: How do I remove a device from my inventory?
  phrasing_ops: 40
  slug: kandji-devices-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Integrations API from Iru — 8 operation(s) for integrations.
  name: Iru Integrations API
  phrasing_intents:
  - id: getApiV1IntegrationsAppleAdePublicKey
    intent: Download the Apple DEP public key
    question: Where do I get the public key for an Apple Business Manager MDM server connection?
  - id: postApiV1IntegrationsAppleAde
    intent: Create an Apple DEP integration
    question: How do I connect Kandji to Apple Business Manager or Apple School Manager?
  - id: postApiV1IntegrationsAppleAdeByAdeTokenIdRenew
    intent: Renew an Apple DEP integration
    question: How do I renew an Apple DEP integration that expired?
  - id: patchApiV1IntegrationsAppleAdeByAdeTokenId
    intent: Update an ADE integration
    question: Can I change the default blueprint, phone number and email of an Apple DE integration?
  - id: getApiV1IntegrationsAppleAdeByAdeTokenId
    intent: Get an Apple DEP integration
    question: What default blueprint and contact details are set on an Apple DEP integration?
  - id: deleteApiV1IntegrationsAppleAdeByAdeTokenId
    intent: Delete an Apple DEP integration
    question: How do I disconnect Kandji from Apple Business Manager?
  - id: getApiV1IntegrationsAppleAde
    intent: List Apple DEP integrations
    question: Which Apple DEP integrations are configured in Kandji?
  - id: getApiV1IntegrationsAppleAdeByAdeTokenIdDevices
    intent: List devices enrolled under an Apple DEP integration
    question: Which devices are enrolled under a given Apple DEP integration?
  phrasing_ops: 11
  slug: kandji-integrations-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Library API from Iru — 13 operation(s) for library.
  name: Iru Library API
  phrasing_intents:
  - id: getApiV1LibraryCustomApps
    intent: List custom apps in the library
    question: Which custom apps are in my Iru library?
  - id: postApiV1LibraryCustomApps
    intent: Create a custom app in the library
    question: How do I add a custom app to the library?
  - id: getApiV1LibraryCustomAppsByLibraryItemId
    intent: Get a custom app
    question: What install type and enforcement does a custom app have?
  - id: patchApiV1LibraryCustomAppsByLibraryItemId
    intent: Update a custom app
    question: Can I change the install enforcement of a custom app?
  - id: deleteApiV1LibraryCustomAppsByLibraryItemId
    intent: Delete a custom app
    question: How do I remove a custom app from the library?
  - id: postApiV1LibraryCustomAppsUpload
    intent: Get upload details for a custom app
    question: How do I upload a custom app file to the library?
  - id: getApiV1LibraryIpaApps
    intent: List in-house apps
    question: Which in-house apps are in my library?
  - id: postApiV1LibraryIpaApps
    intent: Create an in-house app
    question: How do I add an in-house app to the library?
  phrasing_ops: 25
  slug: kandji-library-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Prism API from Iru — 19 operation(s) for prism.
  name: Iru Prism API
  phrasing_intents:
  - id: getApiV1PrismActivationLock
    intent: Get activation lock status for devices
    question: Is activation lock enabled on my Macs?
  - id: getApiV1PrismApps
    intent: List installed applications on devices
    question: Which apps are installed on my Macs and iPads?
  - id: getApiV1PrismApplicationFirewall
    intent: Get macOS application firewall settings
    question: What application firewall rules are set on my Macs?
  - id: getApiV1PrismCellular
    intent: Get cellular attributes for devices
    question: Is cellular data enabled on my iPads?
  - id: getApiV1PrismCertificates
    intent: Get certificate details for devices
    question: Which certificates are installed on my Macs?
  - id: getApiV1PrismDesktopAndScreensaver
    intent: Get macOS desktop and screensaver settings
    question: What desktop and screensaver settings are applied to my Macs?
  - id: getApiV1PrismDeviceInformation
    intent: Get device information attributes
    question: What device information is available for my devices?
  - id: getApiV1PrismFilevault
    intent: Get FileVault status for Macs
    question: Is FileVault enabled on my Macs?
  phrasing_ops: 19
  slug: kandji-prism-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Self Service API from Iru — 1 operation(s) for self service.
  name: Iru Self Service API
  phrasing_intents:
  - id: getApiV1SelfServiceCategories
    intent: List self-service categories
    question: What self-service categories are available for users?
  phrasing_ops: 1
  slug: kandji-self-service-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Settings API from Iru — 1 operation(s) for settings.
  name: Iru Settings API
  phrasing_intents:
  - id: getApiV1SettingsLicensing
    intent: Get licensing and utilization
    question: How many licenses are used versus available in my tenant?
  phrasing_ops: 1
  slug: kandji-settings-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Tags API from Iru — 2 operation(s) for tags.
  name: Iru Tags API
  phrasing_intents:
  - id: getApiV1Tags
    intent: List tags
    question: What tags are configured in Iru?
  - id: postApiV1Tags
    intent: Create a tag
    question: How do I create a new tag?
  - id: patchApiV1TagsByTagId
    intent: Rename a tag
    question: How do I rename an existing tag?
  - id: deleteApiV1TagsByTagId
    intent: Delete a tag
    question: How do I remove a tag?
  phrasing_ops: 4
  slug: kandji-tags-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Threat Details API from Iru — 1 operation(s) for threat details.
  name: Iru Threat Details API
  phrasing_intents:
  - id: getApiV1ThreatDetails
    intent: List endpoint threats
    question: Which devices have malware or potentially unwanted apps detected?
  phrasing_ops: 1
  slug: kandji-threat-details-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Upload To S3 API from Iru — 1 operation(s) for upload to s3.
  name: Iru Upload To S3 API
  phrasing_intents:
  - id: postByPostUrl
    intent: Upload a custom app file to S3
    question: How do I upload a custom application file to S3 using the variable upload URL?
  phrasing_ops: 1
  slug: kandji-upload-to-s3-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Users API from Iru — 2 operation(s) for users.
  name: Iru Users API
  phrasing_intents:
  - id: getApiV1Users
    intent: List users from directory integrations
    question: Which users are synced from my user directory integrations?
  - id: getApiV1UsersByUserId
    intent: Get a user
    question: What details are stored for one user?
  - id: deleteApiV1UsersByUserId
    intent: Delete a user directory integration user
    question: How do I remove a user synced from my directory?
  phrasing_ops: 3
  slug: kandji-users-api
- baseURL: https://your-subdomain.api.kandji.io
  baseurl_source: declared
  description: The Vulnerability Management API from Iru — 5 operation(s) for vulnerability management.
  name: Iru Vulnerability Management API
  phrasing_intents:
  - id: getApiV1VulnerabilityManagementDetections
    intent: List vulnerability detections across the fleet
    question: Which vulnerabilities have been detected across my devices?
  - id: getApiV1VulnerabilityManagementVulnerabilities
    intent: List vulnerabilities grouped by CVE
    question: What vulnerabilities are grouped by CVE?
  - id: getApiV1VulnerabilityManagementVulnerabilitiesByCveId
    intent: Get a vulnerability's description
    question: What does a given CVE vulnerability affect?
  - id: getApiV1VulnerabilityManagementVulnerabilitiesByCveIdDevices
    intent: List devices affected by a vulnerability
    question: Which devices are affected by a particular CVE?
  - id: getApiV1VulnerabilityManagementVulnerabilitiesByCveIdSoftware
    intent: List software affected by a vulnerability
    question: Which software versions are affected by a CVE?
  phrasing_ops: 5
  slug: kandji-vulnerability-management-api
- description: 'REST/JSON API for the Iru (formerly Kandji) endpoint management platform: read fleet data and run device actions, manage apps, Library items, Library uploads, Blueprints, tenant activity, and Automate'
  name: Iru Endpoint Management API
  slug: iru-endpoint-management-api
artifact_total: 36
collections:
- collection_type: open
  name: Iru Endpoint Management API
  slug: open-kandji-endpoint-management
- collection_type: open
  name: Upload to S3
  slug: open-kandji-upload-to-s3
common:
- group: commercial
  href: https://artifacts.apis.io/kandji/plans/kandji-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kandji-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.iru.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/kandji/capabilities/kandji-capability-edges.yml
  title: Iru Business Capability Map
  type: CapabilityMap
  url: capabilities/kandji-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kandji/agentic-access/kandji-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kandji-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kandji/security/kandji-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kandji-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kandji/security/kandji-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kandji-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iru.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.iru.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iru.com/en/endpoint/api/iru-api-overview
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.kandji.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.iru.com/en/endpoint/getting-started/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.kandji.io/
- group: company
  title: ''
  type: Blog
  url: https://www.iru.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kandji-inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iru.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.iru.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://www.iru.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iru.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iru.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://api-docs.kandji.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kandji.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.iru.com/updates/
- group: operate
  title: ''
  type: ChangeLogRSS
  url: https://updates.iru.com/feed-en
- group: operate
  href: https://artifacts.apis.io/kandji/changelog/kandji-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kandji-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.iru.com/security/responsible-disclosure-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.iru.com/security
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/kandji_stock/
- group: docs
  href: https://artifacts.apis.io/kandji/openapi/_original/kandji-endpoint-management-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/kandji-endpoint-management-openapi.json
- group: agent
  href: https://artifacts.apis.io/kandji/mcp/kandji-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kandji-mcp.yml
- group: build
  href: https://artifacts.apis.io/kandji/mcp/kandji-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kandji-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/kandji/packages/kandji-packages.yml
  title: ''
  type: Packages
  url: packages/kandji-packages.yml
- group: build
  href: https://artifacts.apis.io/kandji/cli/kandji-cli.yml
  title: ''
  type: CLI
  url: cli/kandji-cli.yml
- group: agent
  href: https://artifacts.apis.io/kandji/llms/kandji-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kandji-llms.txt
- group: agent
  href: https://artifacts.apis.io/kandji/well-known/kandji-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kandji-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kandji/authentication/kandji-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kandji-authentication.yml
- group: design
  href: https://artifacts.apis.io/kandji/conventions/kandji-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kandji-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kandji/rate-limits/kandji-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kandji-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kandji/errors/kandji-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kandji-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kandji/data-model/kandji-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kandji-data-model.yml
- group: design
  href: https://artifacts.apis.io/kandji/lifecycle/kandji-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kandji-lifecycle.yml
- group: operate
  title: ''
  type: ReleaseStages
  url: https://docs.iru.com/en/iru/platform-overview/iru-release-stages
- group: design
  href: https://artifacts.apis.io/kandji/conformance/kandji-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kandji-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kandji/security/kandji-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kandji-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/kandji/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/kandji/overlays/kandji-endpoint-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kandji-endpoint-management-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/kandji/terms/kandji-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kandji-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kandji/privacy/kandji-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kandji-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kandji/compliance/kandji-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kandji-compliance.yml
- group: other
  href: https://artifacts.apis.io/kandji/eligibility/kandji-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kandji-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kandji/data-license/kandji-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kandji-data-license.yml
created: '2026-08-01'
description: Iru (formerly Kandji) is a San Francisco based endpoint management and security company whose AI-powered platform unifies workforce identity and access, cross-platform endpoint management for macOS, iOS, iPadOS, tvOS, visionOS, Windows and Android, endpoint detection and response, vulnerability management, compliance automation and a customer-facing trust center behind a single agent. The company rebranded from Kandji to Iru on 22 October 2025; the product surface, the developer documentation and the API hostnames still carry the kandji.io domain. The Iru Endpoint Management API is a tenant-scoped REST API published as OpenAPI 3.0.0 and as a public Postman collection, covering devices and device actions, Blueprints, Library Items, Prism inventory reporting, Automated Device Enrollment, tags, users, threats and vulnerabilities, and it also backs a hosted, tenant-scoped Model Context Protocol server for AI assistants.
finops:
- has_sources: true
  method: derived
  name: Iru Finops
  primary_unit: ''
  service_category: ''
  slug: kandji-finops
  template: true
image: https://www.iru.com/hubfs/assets/favicons/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at YOUR_TENANT.connect.iru.com over HTTP.
  name: Iru MCP Server
  slug: iru
modified: '2026-10-06'
name: Iru
nav: Providers
network: true
overview: 'Iru publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Audit API, Behavioral Detections API, Blueprints API, and 13 more. Tagged areas include Company, Device Management, Mobile Device Management, Apple Management, and Endpoint Security.


  The Iru catalog on APIs.io includes 1 Spectral governance ruleset.


  Iru''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Iru Plans Pricing
  plan_count: 1
  slug: kandji-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Iru Rate Limits
  slug: iru-rate-limits
- limit_count: 1
  name: Iru Rate Limits
  slug: kandji-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Iru API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 14
  slug: kandji-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.02
  coverage:
    artifact_dirs: 38
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.0
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 92.9
      derived: 0
      marker_coverage: 0.0
      total: 14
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kandji/kandji-2026-08-07T171059.png
security:
- kind: authentication
  name: Iru Authentication
  slug: iru-authentication
  summary_line: http · 1 scheme
- kind: authentication
  name: Iru Authentication
  slug: kandji-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Iru Domain Security
  slug: kandji-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Iru Vulnerability Disclosure
  slug: kandji-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Iru Trust Center
  slug: kandji-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 6
skills:
- name: Export fleet inventory from Prism
  slug: kandji-export-fleet-inventory
  url: https://artifacts.apis.io/kandji/skills/kandji-export-fleet-inventory.md
- name: Find a device and read its posture
  slug: kandji-find-a-device
  url: https://artifacts.apis.io/kandji/skills/kandji-find-a-device.md
- name: Publish a Custom App and assign it to a Blueprint
  slug: kandji-publish-a-custom-app
  url: https://artifacts.apis.io/kandji/skills/kandji-publish-a-custom-app.md
- name: Renew an Automated Device Enrollment token before it expires
  slug: kandji-renew-ade-token
  url: https://artifacts.apis.io/kandji/skills/kandji-renew-ade-token.md
- name: Run a device action safely
  slug: kandji-run-a-device-action
  url: https://artifacts.apis.io/kandji/skills/kandji-run-a-device-action.md
- name: Triage a CVE across the fleet
  slug: kandji-triage-vulnerabilities
  url: https://artifacts.apis.io/kandji/skills/kandji-triage-vulnerabilities.md
slug: kandji
tags:
- Company
- Device Management
- Mobile Device Management
- Apple Management
- Endpoint Security
- Endpoint Detection and Response
- Vulnerability Management
- Compliance Automation
- Workforce Identity
- IT Operations
- MCP
- Agent-Native
website: https://www.iru.com/
---
