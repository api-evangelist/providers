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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 34.6
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Event management API from CrossEngage — 1 operation(s) for event management.
  name: CrossEngage Event management API
  phrasing_intents:
  - id: SendAnEvent
    intent: Send events for a user
    question: How do I record a user's actions so they show up in their profile?
  phrasing_ops: 1
  slug: crossenagage-event-management-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Lead management API from CrossEngage — 1 operation(s) for lead management.
  name: CrossEngage Lead management API
  phrasing_intents:
  - id: Create&UpdateALead
    intent: Create or update a lead
    question: How do I add a new lead to my CRM?
  phrasing_ops: 1
  slug: crossenagage-lead-management-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Opt-out management API from CrossEngage — 3 operation(s) for opt-out management.
  name: CrossEngage Opt-out management API
  phrasing_intents:
  - id: GetAUser'sStatus
    intent: Check a user's overall status
    question: Is a particular user's account active overall?
  - id: UpdateAUser'sOptOutStatus
    intent: Opt a user out of a channel
    question: How do I opt a user out of email messages?
  - id: ReadAUser'sOptOutStatus
    intent: Read a user's opt-out status
    question: Has a user opted out of a specific channel?
  - id: UpdateAUser'sBlacklistStatus
    intent: Blacklist or unblacklist a user
    question: How do I stop a user from receiving any messages?
  - id: ReadAUser'sBlacklistStatus
    intent: Check a user's blacklist status
    question: Is a user blacklisted from receiving messages?
  phrasing_ops: 5
  slug: crossenagage-opt-out-management-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The product-feed API from CrossEngage — 2 operation(s) for product-feed.
  name: CrossEngage Product Feed API
  phrasing_intents:
  - id: getProductsPage
    intent: List products with pagination
    question: How do I page through my product catalog?
  - id: getProductBySku
    intent: Get a product by SKU
    question: How do I look up one product by its SKU?
  - id: updateOrCreateProduct
    intent: Create or update a product
    question: How do I add a new product to my catalog?
  - id: deleteProductBySku
    intent: Delete a product
    question: How do I remove a product from my catalog?
  phrasing_ops: 4
  slug: crossenagage-product-feed-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The User Attribute Management API from CrossEngage — 2 operation(s) for user attribute management.
  name: CrossEngage User Attribute Management API
  phrasing_intents:
  - id: CreateAttribute
    intent: Create a user attribute
    question: How do I add a new user attribute?
  - id: FetchAttributeList
    intent: List user attributes
    question: Which user attributes are defined in CrossEngage?
  - id: FetchAttribute
    intent: Get a user attribute
    question: What are the details of one user attribute?
  - id: DeleteAttribute
    intent: Delete a user attribute
    question: How do I delete a user attribute?
  phrasing_ops: 4
  slug: crossenagage-user-attribute-management-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The User profile management API from CrossEngage — 5 operation(s) for user profile management.
  name: CrossEngage User profile management API
  phrasing_intents:
  - id: Create&UpdateAUser
    intent: Create or update a user profile
    question: How do I create a new user profile or update an existing one by ID?
  - id: FetchAUser
    intent: Get a user profile by ID
    question: How do I look up a user's profile by their ID?
  - id: DeleteAUser
    intent: Delete a user profile
    question: How do I delete a user from my account?
  - id: Create&UpdateOrDeleteUsersInBulk
    intent: Create, update or delete users in bulk
    question: How many user profiles can I change in a single bulk call?
  - id: GetASingleUserWithEmailAndBu
    intent: Find a user by email and business unit
    question: How do I find a user when I know their email and business unit?
  - id: Create/updateASingleUser
    intent: Create or update a user with email
    question: How do I create a user when I already have their email?
  - id: RetrieveStatus
    intent: Check a user's tracking status
    question: How do I check whether a user was created or updated successfully?
  phrasing_ops: 7
  slug: crossenagage-user-profile-management-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Destination API from CrossEngage — 2 operation(s) for destination.
  name: CrossEngage Destination API
  phrasing_intents:
  - id: GetAllDestinationsAndTheirDetails
    intent: List data export destinations
    question: Which destinations are configured for exporting user and event data?
  - id: GetACertainDestinationAndItsDetails
    intent: Get one data export destination
    question: What are the details of a specific export destination?
  phrasing_ops: 2
  slug: crossenagage-destination-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Detailed API from CrossEngage — 1 operation(s) for detailed.
  name: CrossEngage Detailed API
  phrasing_intents:
  - id: GetDetailedStatistics
    intent: Get detailed per-entitiy statistics
    question: Can I pull detailed statistics for specific stories, campaigns or messages over a date range?
  phrasing_ops: 1
  slug: crossenagage-detailed-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Event Class API from CrossEngage — 1 operation(s) for event class.
  name: CrossEngage Event Class API
  phrasing_intents:
  - id: GetAllEventClasses
    intent: List event classes
    question: Which event classes are defined for my CrossEngage account?
  phrasing_ops: 1
  slug: crossenagage-event-class-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Export API from CrossEngage — 2 operation(s) for export.
  name: CrossEngage Export API
  phrasing_intents:
  - id: GetAllExportsAndTheirDetails
    intent: List data exports and their status
    question: Which data exports have I requested and are they still running?
  - id: RequestAnExport(users)
    intent: Request a raw export of users and events
    question: How do I export all my users and event data to a destination?
  - id: GetACertainExport'sDetails
    intent: Get the details of one export
    question: Has my data export finished and where is the file?
  - id: CancelAnExport
    intent: Cancel a data export
    question: Can I stop a data export that is still running?
  phrasing_ops: 4
  slug: crossenagage-export-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Files API from CrossEngage — 1 operation(s) for files.
  name: CrossEngage Files API
  phrasing_intents:
  - id: UploadAFile
    intent: Upload a file to cloud storage
    question: How do I upload a file so it can be attached to a story or campaign?
  phrasing_ops: 1
  slug: crossenagage-files-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Kpi API from CrossEngage — 2 operation(s) for kpi.
  name: CrossEngage Kpi API
  phrasing_intents:
  - id: GetAllKPIs
    intent: List all KPIs
    question: Which KPIs are available on my account?
  - id: GetACertainKPI
    intent: Get one KPI by ID
    question: How do I look up a single KPI by its ID?
  phrasing_ops: 2
  slug: crossenagage-kpi-api
- baseURL: https://api.crossengage.io
  baseurl_source: declared
  description: The Overall API from CrossEngage — 1 operation(s) for overall.
  name: CrossEngage Overall API
  phrasing_intents:
  - id: GetOverallStatistics
    intent: Get overall stats for stories, campaigns or messages
    question: What is a campaign's overall performance across all its messages?
  phrasing_ops: 1
  slug: crossenagage-overall-api
artifact_total: 33
asyncapis:
- description: ''
  name: Crossenagage Webhooks
  slug: crossenagage-webhooks
collections:
- collection_type: open
  name: File Attachment API
  slug: open-crossenagage-file-attachments-v1
- collection_type: open
  name: Product Feed API
  slug: open-crossenagage-product-feed
- collection_type: open
  name: Raw Export API
  slug: open-crossenagage-raw-export-v1
- collection_type: open
  name: Statistics API
  slug: open-crossenagage-statistics-v1
- collection_type: open
  name: User Management API v1
  slug: open-crossenagage-user-management-v1
- collection_type: open
  name: User Management API v2
  slug: open-crossenagage-user-management-v2
common:
- group: other
  href: https://artifacts.apis.io/crossenagage/capabilities/crossenagage-capability-edges.yml
  title: CrossEngage Business Capability Map
  type: CapabilityMap
  url: capabilities/crossenagage-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/crossenagage/overlays/crossenagage-user-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crossenagage-user-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crossenagage/overlays/crossenagage-user-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crossenagage-user-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crossenagage/overlays/crossenagage-product-feed-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crossenagage-product-feed-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crossenagage/overlays/crossenagage-raw-export-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crossenagage-raw-export-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crossenagage/overlays/crossenagage-statistics-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crossenagage-statistics-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crossenagage/overlays/crossenagage-file-attachments-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crossenagage-file-attachments-v1-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/crossenagage/authentication/crossenagage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crossenagage-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crossenagage/security/crossenagage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crossenagage-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.documentation.crossengage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.crossengage.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.documentation.crossengage.io/
- group: start
  title: ''
  type: Login
  url: https://app.crossengage.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://spotler.com/en-de/pricing
- group: company
  title: ''
  type: Blog
  url: https://spotler.com/en-de/resources
- group: operate
  title: ''
  type: Support
  url: https://documentation.crossengage.io/data-and-engagement-platform/help-and-support/reach-out-to-customer-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://spotler.com/en-de/help-centers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust.spotler.com/privacy-statement
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crossengage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.spotler.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.spotler.com/
- group: auth
  href: https://artifacts.apis.io/crossenagage/security/crossenagage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crossenagage-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.spotler.com/
- group: design
  href: https://artifacts.apis.io/crossenagage/conformance/crossenagage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crossenagage-conformance.yml
- group: design
  href: https://artifacts.apis.io/crossenagage/lifecycle/crossenagage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crossenagage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crossenagage/conventions/crossenagage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crossenagage-conventions.yml
- group: agent
  href: https://artifacts.apis.io/crossenagage/llms/crossenagage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crossenagage-llms.txt
- group: build
  href: https://artifacts.apis.io/crossenagage/packages/crossenagage-packages.yml
  title: ''
  type: Packages
  url: packages/crossenagage-packages.yml
- group: build
  href: https://artifacts.apis.io/crossenagage/packages/crossenagage-packages.yml
  title: ''
  type: SDKs
  url: packages/crossenagage-packages.yml
- group: agent
  href: https://artifacts.apis.io/crossenagage/mcp/crossenagage-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/crossenagage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crossenagage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crossenagage/errors/crossenagage-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crossenagage-error-codes.yml
- group: design
  href: https://artifacts.apis.io/crossenagage/asyncapi/crossenagage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crossenagage-webhooks.yml
- group: design
  href: https://artifacts.apis.io/crossenagage/data-model/crossenagage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crossenagage-data-model.yml
- group: design
  href: https://artifacts.apis.io/crossenagage/components/crossenagage-components.yml
  title: ''
  type: Components
  url: components/crossenagage-components.yml
- group: commercial
  href: https://artifacts.apis.io/crossenagage/plans/crossenagage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crossenagage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crossenagage/rate-limits/crossenagage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crossenagage-rate-limits.yml
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/7f6c14ba49835c19dbd7
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CrossEngage
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.crossengage.io/documentation-guide
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trust.spotler.com/general-terms-and-conditions-de
- group: commercial
  href: https://artifacts.apis.io/crossenagage/terms/crossenagage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crossenagage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crossenagage/eligibility/crossenagage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crossenagage-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crossenagage/data-license/crossenagage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crossenagage-data-license.yml
created: '2026-07-17'
description: CrossEngage is a Berlin-based customer data and cross-channel marketing platform (a Customer Data Platform / CDP) founded in 2015 and backed by Earlybird Venture Capital. It unifies first-party customer data into 360-degree profiles, builds no-code predictive AI/ML models for customer lifetime value and behavior, manages audiences with drag-and-drop segmentation, and orchestrates real-time cross-channel customer journeys across email, push, SMS, WhatsApp and webhooks. Following its acquisition by Spotler, the product is sold as Spotler Activate Pro. CrossEngage exposes six REST APIs on api.crossengage.io — User Management v1 and v2, Product Feed, Raw Export, Statistics and File Attachments — totalling 37 operations. Five are published as API Blueprint documents and one (Product Feed) as Swagger 2.0, all served from Apiary and embedded in the reference site at api.documentation.crossengage.io. Authentication is a static X-XNG-AuthToken header paired with a required X-XNG-ApiVersion
  header; there is no OAuth surface. Product documentation is published at documentation.crossengage.io, which serves a first-party llms.txt index of all 219 pages.
finops:
- has_sources: true
  method: derived
  name: CrossEngage Finops
  primary_unit: subscription
  service_category: ''
  slug: crossenagage-finops
  template: false
image: https://api.documentation.crossengage.io/wp-content/uploads/cropped-favicon-96x96-1-192x192.png
layout: provider
modified: '2026-08-13'
name: CrossEngage
nav: Providers
network: true
overview: 'CrossEngage publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Event management API, Lead management API, Opt-out management API, and 10 more. Tagged areas include Company, Customer Data Platform, Marketing, Customer Engagement, and Marketing Automation.


  The CrossEngage catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CrossEngage''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, getting-started guide, and 37 more developer resources.'
plans:
- name: CrossEngage Plans Pricing
  plan_count: 3
  slug: crossenagage-plans-pricing
- name: CrossEngage Price Estimates
  plan_count: 0
  slug: crossenagage-price-estimates
random_paper: 26
rate_limits:
- limit_count: 0
  name: CrossEngage Rate Limits
  slug: crossenagage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: CrossEngage API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 4
  slug: crossenagage-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.68
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 48.5
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 65.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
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
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/crossenagage/crossenagage-2026-07-25T210755.png
security:
- kind: authentication
  name: CrossEngage Authentication
  slug: crossenagage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CrossEngage Domain Security
  slug: crossenagage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CrossEngage Vulnerability Disclosure
  slug: crossenagage-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: CrossEngage Trust Center
  slug: crossenagage-trust-center
  summary_line: ISO/IEC 27001:2022, CSA STAR Certification, GDPR
skill_count: 4
skills:
- name: Export raw user and event data out of CrossEngage
  slug: crossenagage-export-raw-data
  url: https://artifacts.apis.io/crossenagage/skills/crossenagage-export-raw-data.md
- name: Maintain the CrossEngage product catalogue
  slug: crossenagage-maintain-product-catalogue
  url: https://artifacts.apis.io/crossenagage/skills/crossenagage-maintain-product-catalogue.md
- name: Report on CrossEngage campaign performance
  slug: crossenagage-report-campaign-performance
  url: https://artifacts.apis.io/crossenagage/skills/crossenagage-report-campaign-performance.md
- name: Sync customer profiles into CrossEngage
  slug: crossenagage-sync-user-profiles
  url: https://artifacts.apis.io/crossenagage/skills/crossenagage-sync-user-profiles.md
slug: crossenagage
tags:
- Company
- Customer Data Platform
- Marketing
- Customer Engagement
- Marketing Automation
- Cross-Channel
- Personalization
- Predictive Analytics
- Segmentation
- Campaign Management
- Product Feeds
- Data Export
- Webhook
- Web Tracking
- Germany
website: https://api.documentation.crossengage.io/
---
