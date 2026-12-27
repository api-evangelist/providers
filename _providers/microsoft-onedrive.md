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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1041
  human_in_the_loop: 3
  name: Microsoft OneDrive Agentic Access
  operation_count: 2078
  slug: microsoft-onedrive-agentic-access
  summary_line: 2078 operations · 1041 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: 'The OneDrive File Picker is a JavaScript SDK that provides a pre-built UI component for selecting files from OneDrive within web applications. It handles authentication, file browsing, and selection, '
  name: OneDrive File Picker
  slug: file-picker
- description: File Sharing and Storage
  name: OneDrive
  slug: onedrive
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The drives.drive.Actions API from Microsoft OneDrive — 135 operation(s) for drives.drive.actions.
  name: Microsoft OneDrive Drives.drive.Actions API
  slug: microsoft-onedrive-drives-drive-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The drives.drive API from Microsoft OneDrive — 2 operation(s) for drives.drive.
  name: Microsoft OneDrive Drives.drive API
  phrasing_intents:
  - id: drives.drive.ListDrive
    intent: List OneDrive and SharePoint drives
    question: Which OneDrive and SharePoint drives do I have access to?
  - id: drives.drive.CreateDrive
    intent: Create a new drive
    question: How do I create a new SharePoint document library drive?
  - id: drives.drive.GetDrive
    intent: Get a drive
    question: What type and owner does a particular drive have?
  - id: drives.drive.UpdateDrive
    intent: Update a drive
    question: Can I change the type of an existing drive?
  - id: drives.drive.DeleteDrive
    intent: Delete a drive
    question: How do I delete a SharePoint document library drive?
  phrasing_ops: 5
  slug: microsoft-onedrive-drives-drive-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The drives.drive.Functions API from Microsoft OneDrive — 599 operation(s) for drives.drive.functions.
  name: Microsoft OneDrive Drives.drive.Functions API
  slug: microsoft-onedrive-drives-drive-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The drives.driveItem API from Microsoft OneDrive — 792 operation(s) for drives.driveitem.
  name: Microsoft OneDrive Drives.drive Item API
  slug: microsoft-onedrive-drives-driveitem-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The drives.list API from Microsoft OneDrive — 87 operation(s) for drives.list.
  name: Microsoft OneDrive Drives.list API
  phrasing_intents:
  - id: drives.GetList
    intent: Get the SharePoint list behind a drive
    question: What SharePoint document library list sits behind a OneDrive for Business drive?
  - id: drives.UpdateList
    intent: Rename or update a drive's SharePoint list
    question: How do I rename the SharePoint document library behind a OneDrive drive?
  - id: drives.DeleteList
    intent: Delete the SharePoint list behind a drive
    question: Can I delete the SharePoint document library behind a OneDrive drive?
  - id: drives.list.ListColumns
    intent: List the columns of a drive's SharePoint list
    question: What columns are in the SharePoint document library behind a OneDrive drive?
  - id: drives.list.CreateColumns
    intent: Add a column to a drive's SharePoint list
    question: How do I add a new column to the SharePoint document library behind a OneDrive drive?
  - id: drives.list.GetColumns
    intent: Get one column of a drive's SharePoint list
    question: What type and settings does a specific column on a drive's list have?
  - id: drives.list.UpdateColumns
    intent: Rename or update a column on a drive's SharePoint list
    question: How do I rename a column on the SharePoint document library behind a OneDrive drive?
  - id: drives.list.DeleteColumns
    intent: Delete a column from a drive's SharePoint list
    question: Can I delete a column from the SharePoint document library behind a OneDrive drive?
  phrasing_ops: 134
  slug: microsoft-onedrive-drives-list-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The drives.user API from Microsoft OneDrive — 8 operation(s) for drives.user.
  name: Microsoft OneDrive Drives.user API
  phrasing_intents:
  - id: drives.GetCreatedByUser
    intent: Get who created a drive
    question: Who created a particular SharePoint drive?
  - id: drives.createdByUser.GetMailboxSettings
    intent: Get the mailbox settings of a drive's creator
    question: What locale and time zone settings does the user who created a drive have?
  - id: drives.createdByUser.UpdateMailboxSettings
    intent: Update the mailbox settings of a drive's creator
    question: How do I change the time zone on the user who created a drive?
  - id: drives.createdByUser.ListServiceProvisioningErrors
    intent: List provisioning errors for a drive's creator
    question: Which provisioning errors are recorded for the user who created a drive?
  - id: drives.createdByUser.ServiceProvisioningErrors.GetCount-37a0
    intent: Count provisioning errors for a drive's creator
    question: How many provisioning errors exist for the user who created a drive?
  - id: drives.GetLastModifiedByUser
    intent: Get who last modified a drive
    question: Who made the most recent change to a SharePoint drive?
  - id: drives.lastModifiedByUser.GetMailboxSettings
    intent: Get the mailbox settings of a drive's last modifier
    question: What locale and time zone settings does the user who last modified a drive have?
  - id: drives.lastModifiedByUser.UpdateMailboxSettings
    intent: Update the mailbox settings of a drive's last modifier
    question: How do I change the time zone on the user who last modified a drive?
  phrasing_ops: 10
  slug: microsoft-onedrive-drives-user-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.drive API from Microsoft OneDrive — 3 operation(s) for groups.drive.
  name: Microsoft OneDrive Groups.drive API
  phrasing_intents:
  - id: groups.ListDrives
    intent: List the group's OneDrive for Business drives
    question: Which group drives exist for a team?
  - id: groups.GetDrives
    intent: Get a group's drive
    question: How do I look up one drive of a group?
  - id: groups.drives.GetCount-9ca4
    intent: Count the drives of a group
    question: How many drives does a group have?
  phrasing_ops: 3
  slug: microsoft-onedrive-groups-drive-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.site API from Microsoft OneDrive — 4 operation(s) for groups.site.
  name: Microsoft OneDrive Groups.site API
  phrasing_intents:
  - id: groups.sites.ListDrives
    intent: List document libraries on a group site
    question: Which document libraries are on a group site?
  - id: groups.sites.GetDrives
    intent: Get a document library on a group site
    question: How do I look up one document library on a group site?
  - id: groups.sites.drives.GetCount-ba0d
    intent: Count document libraries on a group site
    question: How many document libraries are on a group site?
  - id: groups.sites.getByPath.ListDrives
    intent: List drives under a SharePoint group site
    question: Which document libraries live under a group's SharePoint site?
  phrasing_ops: 4
  slug: microsoft-onedrive-groups-site-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.drive API from Microsoft OneDrive — 3 operation(s) for me.drive.
  name: Microsoft OneDrive Me.drive API
  phrasing_intents:
  - id: me.ListDrives
    intent: List the drives available to me
    question: Which OneDrive and SharePoint drives does the signed-in user have access to?
  - id: me.GetDrives
    intent: Get one of my drives
    question: How do I look up a single drive by its ID?
  - id: me.drives.GetCount-2023
    intent: Count my drives
    question: How many drives does the signed-in user have?
  phrasing_ops: 3
  slug: microsoft-onedrive-me-drive-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.drive API from Microsoft OneDrive — 4 operation(s) for sites.drive.
  name: Microsoft OneDrive Sites.drive API
  phrasing_intents:
  - id: sites.ListDrives
    intent: List the document libraries of a site
    question: Which document libraries live under a SharePoint site?
  - id: sites.GetDrives
    intent: Get one drive of a site
    question: How do I look up a single document library on a site?
  - id: sites.drives.GetCount-5071
    intent: Count the drives of a site
    question: How many document libraries does a site have?
  - id: sites.getByPath.ListDrives
    intent: List drives at a path within a site
    question: Can I list the drives under a folder path within a site?
  phrasing_ops: 4
  slug: microsoft-onedrive-sites-drive-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.drive API from Microsoft OneDrive — 3 operation(s) for users.drive.
  name: Microsoft OneDrive Users.drive API
  phrasing_intents:
  - id: users.ListDrives
    intent: List a user's drives
    question: Which OneDrive drives does a user have?
  - id: users.GetDrives
    intent: Get a user's drive
    question: How do I look up one drive of a user by its ID?
  - id: users.drives.GetCount-7cd7
    intent: Count a user's drives
    question: How many drives does a user have?
  phrasing_ops: 3
  slug: microsoft-onedrive-users-drive-api
artifact_total: 43
collections:
- collection_type: open
  name: Microsoft OneDrive API (Microsoft Graph) DriveItems API
  slug: open-microsoft-onedrive-driveitems-api
- collection_type: open
  name: Microsoft OneDrive API (Microsoft Graph) DriveItems Drives API
  slug: open-microsoft-onedrive-drives-api
- collection_type: open
  name: Microsoft OneDrive API (Microsoft Graph) DriveItems Sharing API
  slug: open-microsoft-onedrive-sharing-api
- collection_type: open
  name: Microsoft OneDrive API (Microsoft Graph)
  slug: open-microsoft-onedrive
common:
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/rules/microsoft-onedrive-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-onedrive-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/json-ld/microsoft-onedrive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-onedrive-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/vocabulary/microsoft-onedrive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-onedrive-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-onedrive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/data-model/microsoft-onedrive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-onedrive-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/conventions/microsoft-onedrive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-onedrive-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/lifecycle/microsoft-onedrive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-onedrive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/errors/microsoft-onedrive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-onedrive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onedrive/conformance/microsoft-onedrive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-onedrive-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-onedrive/llms/microsoft-onedrive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-onedrive-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-onedrive/well-known/microsoft-onedrive-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-onedrive-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-onedrive/well-known/microsoft-onedrive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-onedrive-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onedrive/hosts/microsoft-onedrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-onedrive-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-onedrive/integrations/microsoft-onedrive-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-onedrive-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onedrive/vendors/microsoft-onedrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-onedrive-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-onedrive/packages/microsoft-onedrive-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-onedrive-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/analyticsonazure
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/onedrive/developer/rest-api/getting-started/
- group: commercial
  href: https://artifacts.apis.io/microsoft-onedrive/plans/microsoft-onedrive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-onedrive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-onedrive/rate-limits/microsoft-onedrive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-onedrive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-onedrive/finops/microsoft-onedrive-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-onedrive-finops.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-onedrive/security/microsoft-onedrive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-onedrive-vulnerability-disclosure.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: agent
  href: https://artifacts.apis.io/microsoft-onedrive/agentic-access/microsoft-onedrive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-onedrive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-onedrive/security/microsoft-onedrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-onedrive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-onedrive/authentication/microsoft-onedrive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-onedrive-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneDrive
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-365/onedrive/online-cloud-storage
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/onedrive/developer/
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-onedrive/terms/microsoft-onedrive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-onedrive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onedrive/privacy/microsoft-onedrive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-onedrive-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-onedrive/deprecation/microsoft-onedrive-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-onedrive-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onedrive/eligibility/microsoft-onedrive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-onedrive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-onedrive/ai-preferences/microsoft-onedrive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-onedrive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-onedrive/data-license/microsoft-onedrive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-onedrive-data-license.yml
created: '2024-01-01'
description: Microsoft OneDrive is a cloud-based file storage and synchronization service. It provides APIs through Microsoft Graph for accessing, managing, and sharing files and folders stored in OneDrive personal and OneDrive for Business.
finops:
- has_sources: false
  method: generated
  name: Microsoft OneDrive Finops
  primary_unit: request
  service_category: API
  slug: microsoft-onedrive-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-onedrive.png
json_schemas:
- name: Base collection pagination and count responses
  property_count: 2
  slug: microsoft-onedrive-base-collection-pagination-count-response
- name: GenericList
  property_count: 1
  slug: microsoft-onedrive-generic-list
- name: GenericObject
  property_count: 0
  slug: microsoft-onedrive-generic-object
- name: microsoft.graph.columnDefinition
  property_count: 34
  slug: microsoft-onedrive-microsoft-graph-column-definition
- name: microsoft.graph.contentType
  property_count: 21
  slug: microsoft-onedrive-microsoft-graph-content-type
- name: microsoft.graph.driveItem
  property_count: 46
  slug: microsoft-onedrive-microsoft-graph-drive-item
- name: microsoft.graph.drive
  property_count: 24
  slug: microsoft-onedrive-microsoft-graph-drive
- name: mailboxSettings
  property_count: 10
  slug: microsoft-onedrive-microsoft-graph-mailbox-settings
- name: microsoft.graph.permission
  property_count: 13
  slug: microsoft-onedrive-microsoft-graph-permission
- name: microsoft.graph.subscription
  property_count: 19
  slug: microsoft-onedrive-microsoft-graph-subscription
- name: microsoft.graph.user
  property_count: 139
  slug: microsoft-onedrive-microsoft-graph-user
- name: microsoft.graph.workbookChart
  property_count: 14
  slug: microsoft-onedrive-microsoft-graph-workbook-chart
- name: microsoft.graph.workbookRange
  property_count: 22
  slug: microsoft-onedrive-microsoft-graph-workbook-range
- name: microsoft.graph.workbookRangeView
  property_count: 14
  slug: microsoft-onedrive-microsoft-graph-workbook-range-view
- name: microsoft.graph.workbookTable
  property_count: 16
  slug: microsoft-onedrive-microsoft-graph-workbook-table
jsonld:
- class_count: 1
  name: Microsoft Onedrive Context
  property_count: 1
  slug: microsoft-onedrive-context
layout: provider
modified: '2026-05-19'
name: Microsoft OneDrive
nav: Providers
network: true
overview: 'Microsoft OneDrive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Drives.drive.Actions API, Drives.drive API, Drives.drive.Functions API, and 10 more. Tagged areas include Cloud Storage, File Storage, File, Microsoft, and Microsoft 365.


  The Microsoft OneDrive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft OneDrive''s developer surface includes changelog, engineering blog, getting-started guide, authentication, developer portal, documentation, support, and 39 more developer resources.'
plans:
- name: Microsoft OneDrive Plans Pricing
  plan_count: 3
  slug: microsoft-onedrive-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Microsoft OneDrive Rate Limits
  slug: microsoft-onedrive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Microsoft OneDrive API Rules
  rule_count: 43
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 5
  slug: microsoft-onedrive-rules
score:
  band: developing
  composite: 54.1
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
    base: 51.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.08
  coverage:
    artifact_dirs: 42
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 60.0
    developer_ergonomics: 64.5
    discoverability: 76.8
    operational_transparency: 40.5
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/microsoft-onedrive/microsoft-onedrive-2026-06-20T185515.png
security:
- kind: authentication
  name: Microsoft OneDrive Authentication
  slug: microsoft-onedrive-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Microsoft OneDrive Domain Security
  slug: microsoft-onedrive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft OneDrive Vulnerability Disclosure
  slug: microsoft-onedrive-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: microsoft-onedrive-browse-and-upload
  slug: microsoft-onedrive-browse-and-upload
  url: https://artifacts.apis.io/microsoft-onedrive/skills/microsoft-onedrive-browse-and-upload.md
- name: microsoft-onedrive-share-item
  slug: microsoft-onedrive-share-item
  url: https://artifacts.apis.io/microsoft-onedrive/skills/microsoft-onedrive-share-item.md
slug: microsoft-onedrive
tags:
- Cloud Storage
- File Storage
- File
- Microsoft
- Microsoft 365
website: https://www.microsoft.com/en-us/microsoft-365/onedrive/online-cloud-storage
---
