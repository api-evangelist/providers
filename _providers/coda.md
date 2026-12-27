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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 1
  name: Coda Agentic Access
  operation_count: 124
  slug: coda-agentic-access
  summary_line: 124 operations · 57 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: At this time, the API exposes some limited information about your account. However, `/whoami` is a good endpoint to hit to verify that you're hitting the API correctly and that your token is working a
  name: Coda Account API
  phrasing_intents:
  - id: whoami
    intent: Get the current user's info
    question: Which user am I authenticated as in Coda?
  phrasing_ops: 1
  slug: coda-account-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API offers analytics data for your docs and Packs over time.
  name: Coda Analytics API
  phrasing_intents:
  - id: listDocAnalytics
    intent: List daily analytics for docs
    question: How much daily activity has each of my docs had?
  - id: listPageAnalytics
    intent: List daily page analytics for a doc
    question: How many page views did each page of a doc get each day?
  - id: listDocAnalyticsSummary
    intent: Summarize doc analytics
    question: What is the overall summary of analytics across my docs?
  - id: listPackAnalytics
    intent: List daily analytics for Packs
    question: How much daily activity have my Packs had?
  - id: listPackAnalyticsSummary
    intent: Summarize Pack analytics
    question: What is the overall summary of analytics for my Packs?
  - id: listPackFormulaAnalytics
    intent: List daily analytics for Pack formulas
    question: How often are my Pack formulas used each day?
  - id: getAnalyticsLastUpdated
    intent: Get the last analytics update day
    question: When were the analytics last updated?
  phrasing_ops: 7
  slug: coda-analytics-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API allows you to trigger automations.
  name: Coda Automations API
  phrasing_intents:
  - id: triggerWebhookAutomation
    intent: Trigger a webhook automation
    question: How do I fire a webhook automation from my own app?
  phrasing_ops: 1
  slug: coda-automations-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: While columns in Coda have user-friendly names, they also have immutable IDs that are used when reading and writing rows. These endpoints let you query the columns in a table and get basic information
  name: Coda Columns API
  phrasing_intents:
  - id: listColumns
    intent: List the columns of a table
    question: What columns exist in a table in my Coda doc?
  - id: getColumn
    intent: Get a column's details
    question: How do I look up one column in a table by name?
  phrasing_ops: 2
  slug: coda-columns-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Controls provide a user-friendly way to input a value that can affect other parts of the doc. This API lets you list controls and get their current values.
  name: Coda Controls API
  phrasing_intents:
  - id: listControls
    intent: List controls in a doc
    question: Which controls are in a Coda doc?
  - id: getControl
    intent: Get a control in a doc
    question: How do I look up one control in a doc?
  phrasing_ops: 2
  slug: coda-controls-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: The CustomDocDomains API from Coda — 3 operation(s) for customdocdomains.
  name: Coda CustomDocDomains API
  phrasing_intents:
  - id: listCustomDocDomains
    intent: List custom domains on a published doc
    question: Which custom domains are attached to my published Coda doc?
  - id: addCustomDocDomain
    intent: Add a custom domain to a published doc
    question: How do I point my own domain at a published Coda doc?
  - id: deleteCustomDocDomain
    intent: Remove a custom domain from a published doc
    question: How do I stop a custom domain from pointing at my published doc?
  - id: updateCustomDocDomain
    intent: Update a custom domain on a published doc
    question: Can I change the settings of a custom domain on my doc?
  - id: getCustomDocDomainProvider
    intent: Find the provider of a custom domain
    question: Which registrar hosts the DNS for my custom doc domain?
  phrasing_ops: 5
  slug: coda-customdocdomains-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Coda docs are foundational, top-level collaborative projects that contain pages. The API lets you list and search your docs to obtain basic metadata like titles and ownership information.
  name: Coda Docs API
  phrasing_intents:
  - id: listDocs
    intent: List Coda docs
    question: Which Coda docs have I opened recently?
  - id: createDoc
    intent: Create a Coda doc
    question: How do I create a new blank Coda doc?
  - id: getDoc
    intent: Get a Coda doc's metadata
    question: What metadata is stored for a Coda doc?
  - id: deleteDoc
    intent: Delete a Coda doc
    question: How do I delete a Coda doc?
  - id: updateDoc
    intent: Rename or icon a Coda doc
    question: Can I rename a Coda doc?
  phrasing_ops: 5
  slug: coda-docs-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Folders help you organize your docs within workspaces. This API lets you list, create, update, and delete folders.
  name: Coda Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders
    question: Which folders do I have access to in Coda?
  - id: createFolder
    intent: Create a folder
    question: How do I create a new folder in a workspace?
  - id: getFolder
    intent: Get a folder
    question: What are the details of one folder?
  - id: updateFolder
    intent: Rename or redescribe a folder
    question: Can I rename a folder?
  - id: deleteFolder
    intent: Delete an empty folder
    question: How do I delete a folder?
  phrasing_ops: 5
  slug: coda-folders-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Formulas can be great for performing one-off computations, or used with tables and other formulas to compute a single value. With this API, you can discover formulas in a doc and obtain computed resul
  name: Coda Formulas API
  phrasing_intents:
  - id: listFormulas
    intent: List named formulas in a doc
    question: Which named formulas are defined in a Coda doc?
  - id: getFormula
    intent: Get a formula's definition
    question: What does a particular formula in a doc return?
  phrasing_ops: 2
  slug: coda-formulas-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: The Go Links API from Coda — 1 operation(s) for go links.
  name: Coda Go Links API
  phrasing_intents:
  - id: addGoLink
    intent: Create a go link
    question: How do I create a go link that redirects to a URL?
  phrasing_ops: 1
  slug: coda-go-links-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: These endpoints wouldn't fit anywhere else, but you may find them useful when working with Coda.
  name: Coda Miscellaneous API
  phrasing_intents:
  - id: resolveBrowserLink
    intent: Resolve a browser link to a Coda object
    question: How do I find the object a Coda browser link points to?
  - id: getMutationStatus
    intent: Check the status of a document mutation
    question: Has my asynchronous document mutation finished?
  phrasing_ops: 2
  slug: coda-miscellaneous-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API allows you to manage Packs that you have developed as well as list publicly available Coda packs.
  name: Coda Packs API
  phrasing_intents:
  - id: listPacks
    intent: List accessible Packs
    question: Which Packs have I been given access to?
  - id: createPack
    intent: Create a new Pack
    question: How do I register a new Pack with Coda?
  - id: getPack
    intent: Get a Pack
    question: What are the details of one Pack?
  - id: updatePack
    intent: Update a Pack's details
    question: Can I change a Pack's name or description?
  - id: deletePack
    intent: Delete a Pack
    question: How do I delete a Pack I no longer need?
  - id: getPackConfigurationSchema
    intent: Get a Pack's configuration schema
    question: What configuration fields does a Pack accept?
  - id: listPackVersions
    intent: List a Pack's versions
    question: What versions exist for a Pack?
  - id: getNextPackVersion
    intent: Get the next version number for a Pack
    question: What version number comes next for my Pack?
  phrasing_ops: 60
  slug: coda-packs-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Pages in Coda offer canvases containing rich text, tables, controls, and other objects. At this time, this API lets you list and access pages in a doc.
  name: Coda Pages API
  phrasing_intents:
  - id: listPages
    intent: List pages in a doc
    question: What pages are in a Coda doc?
  - id: createPage
    intent: Create a page in a doc
    question: How do I add a new page to a Coda doc?
  - id: getPage
    intent: Get a page's details
    question: What are the details of a page in a doc?
  - id: updatePage
    intent: Update a page's properties
    question: How do I rename or hide a page?
  - id: deletePage
    intent: Delete a page
    question: How do I delete a page from a doc?
  - id: listPageContent
    intent: List the content elements of a page
    question: What text and elements are on a page?
  - id: deletePageContent
    intent: Delete content from a page
    question: How do I clear all the content out of a page?
  - id: beginPageContentExport
    intent: Export a page's content
    question: How do I export a page's content to a file?
  phrasing_ops: 9
  slug: coda-pages-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API lets you manage sharing and permissions for your docs.
  name: Coda Permissions API
  phrasing_intents:
  - id: getSharingMetadata
    intent: Get sharing metadata for a doc
    question: Who has access to a Coda doc and how is it shared?
  - id: getPermissions
    intent: List permissions on a doc
    question: What specific permissions have been granted on a document?
  - id: addPermission
    intent: Grant a principal access to a doc
    question: How do I share a document with a user or group?
  - id: deletePermission
    intent: Revoke a permission on a doc
    question: How do I remove someone's access to a document?
  - id: searchPrincipals
    intent: Find users or groups to share a doc with
    question: Who can I share a document with, by name?
  - id: getAclSettings
    intent: Get a doc's ACL settings
    question: What ACL settings are configured on a document?
  - id: updateAclSettings
    intent: Change a doc's ACL settings
    question: How do I stop editors from changing a document's permissions?
  phrasing_ops: 7
  slug: coda-permissions-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Coda docs can be published publicly and associated with categories to help the world discover them. This API lets you manage the publishing settings of your docs.
  name: Coda Publishing API
  phrasing_intents:
  - id: listCategories
    intent: List doc categories
    question: What categories can I publish a doc into?
  - id: publishDoc
    intent: Publish a doc
    question: How do I publish a doc so people can find it?
  - id: unpublishDoc
    intent: Unpublish a doc
    question: How do I unpublish a doc I published?
  phrasing_ops: 3
  slug: coda-publishing-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: You'll likely use this part of the API the most. These endpoints let you retrieve row data from tables in Coda as well as create, upsert, update, and delete them. Most of these endpoints work for both
  name: Coda Rows API
  phrasing_intents:
  - id: listRows
    intent: List rows in a table
    question: How do I pull all the rows out of a Coda table?
  - id: upsertRows
    intent: Insert or update table rows
    question: How do I insert new rows into a Coda table?
  - id: deleteRows
    intent: Delete several rows from a table
    question: How do I delete multiple rows from a Coda table at once?
  - id: getRow
    intent: Get one row from a table
    question: How do I read a single row in a Coda table by its ID?
  - id: updateRow
    intent: Update one row in a table
    question: How do I change a single row in a Coda table?
  - id: deleteRow
    intent: Delete one row from a table
    question: How do I delete a single row from a Coda table?
  - id: pushButton
    intent: Run a button on a row
    question: How do I trigger a button on a row in a Coda table?
  phrasing_ops: 7
  slug: coda-rows-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: The Tables API from Coda — 2 operation(s) for tables.
  name: Coda Tables API
  phrasing_intents:
  - id: listTables
    intent: List tables in a Coda doc
    question: Which tables and views are in a Coda doc?
  - id: getTable
    intent: Get a table or view
    question: What are the details of a specific table or view?
  phrasing_ops: 2
  slug: coda-tables-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API allows you to manage your workspace's membership and get analytics on membership over time.
  name: Coda Workspaces API
  phrasing_intents:
  - id: listWorkspaceMembers
    intent: List members of a workspace
    question: Who are the members of my Coda workspace?
  - id: changeUserRole
    intent: Change a workspace user's role
    question: How do I make someone an admin in my workspace?
  - id: listWorkspaceRoleActivity
    intent: Show how workspace roles changed over time
    question: How has the membership role count changed over time in my workspace?
  phrasing_ops: 3
  slug: coda-workspaces-api
artifact_total: 48
asyncapis:
- description: AsyncAPI description of Coda's documented automation/webhook surface. Coda does NOT publish an outbound webhook subscription API in the public REST reference. The documented eventing surface is inboun
  name: Coda Automations Push API
  slug: coda-automations-asyncapi
collections:
- collection_type: open
  name: Coda Account API
  slug: open-coda-account-api
- collection_type: open
  name: Coda Account Analytics API
  slug: open-coda-analytics-api
- collection_type: open
  name: Coda Account Automations API
  slug: open-coda-automations-api
- collection_type: open
  name: Coda Account Columns API
  slug: open-coda-columns-api
- collection_type: open
  name: Coda Account Controls API
  slug: open-coda-controls-api
- collection_type: open
  name: Coda Account CustomDocDomains API
  slug: open-coda-customdocdomains-api
- collection_type: open
  name: Coda Account Docs API
  slug: open-coda-docs-api
- collection_type: open
  name: Coda Account Folders API
  slug: open-coda-folders-api
- collection_type: open
  name: Coda Account Formulas API
  slug: open-coda-formulas-api
- collection_type: open
  name: Coda Account Go Links API
  slug: open-coda-go-links-api
- collection_type: open
  name: Coda Account Miscellaneous API
  slug: open-coda-miscellaneous-api
- collection_type: open
  name: Coda Account Packs API
  slug: open-coda-packs-api
- collection_type: open
  name: Coda Account Pages API
  slug: open-coda-pages-api
- collection_type: open
  name: Coda Account Permissions API
  slug: open-coda-permissions-api
- collection_type: open
  name: Coda Account Publishing API
  slug: open-coda-publishing-api
- collection_type: open
  name: Coda Account Rows API
  slug: open-coda-rows-api
- collection_type: open
  name: Coda Account Tables API
  slug: open-coda-tables-api
- collection_type: open
  name: Coda Account Workspaces API
  slug: open-coda-workspaces-api
- collection_type: open
  name: Coda API
  slug: open-coda
common:
- group: other
  href: https://artifacts.apis.io/coda/capabilities/coda-capability-edges.yml
  title: Coda Business Capability Map
  type: CapabilityMap
  url: capabilities/coda-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coda/agentic-access/coda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coda/security/coda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coda/security/coda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coda/security/coda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coda/authentication/coda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coda-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codainc
- group: company
  title: ''
  type: Website
  url: https://coda.io/
- group: docs
  title: ''
  type: Documentation
  url: https://coda.io/developers/apis/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://coda.io/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/coda
- group: commercial
  href: https://artifacts.apis.io/coda/plans/coda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coda/rate-limits/coda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coda/finops/coda-finops.yml
  title: ''
  type: FinOps
  url: finops/coda-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://coda.io/blog
- group: other
  href: https://artifacts.apis.io/coda/compliance/coda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coda-compliance.yml
created: '2026-05-08'
description: Coda is an all-in-one doc platform combining documents, spreadsheets, and apps. The Coda API exposes docs, pages, tables, rows, columns, controls, formulas, automations, packs, permissions, and analytics for programmatic integration.
finops:
- has_sources: true
  method: derived
  name: Coda Finops
  primary_unit: doc maker, billed annually
  service_category: ''
  slug: coda-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coda.png
layout: provider
modified: '2026-05-30'
name: Coda
nav: Providers
network: true
overview: 'Coda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Analytics API, Automations API, and 15 more. Tagged areas include Productivity, Docs, No-Code, Collaboration, and Database.


  The Coda catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coda''s developer surface includes authentication, documentation, pricing, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Coda Plans Pricing
  plan_count: 4
  slug: coda-plans-pricing
- name: Coda Price Estimates
  plan_count: 0
  slug: coda-price-estimates
random_paper: 7
rate_limits:
- limit_count: 3
  name: Coda Rate Limits
  slug: coda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Coda — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: coda-asyncapi-spectral-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 11.4
    contract_quality: 64.8
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/coda/coda-2026-06-20T174651.png
security:
- kind: authentication
  name: Coda Authentication
  slug: coda-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coda Domain Security
  slug: coda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coda Vulnerability Disclosure
  slug: coda-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Coda Trust Center
  slug: coda-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR
slug: coda
tags:
- Productivity
- Docs
- No-Code
- Collaboration
- Database
- Knowledge Management
website: https://coda.io/
---
