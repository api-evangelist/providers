---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_skills: derived
    agentic_access: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-11-28'
api_count: 2
apis:
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Clients API from D-Tools — 4 operation(s) for clients.
  name: D-Tools Clients API
  slug: d-tools-clients-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Files API from D-Tools — 1 operation(s) for files.
  name: D-Tools Files API
  slug: d-tools-files-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: The Message API from D-Tools — 2 operation(s) for message.
  name: D-Tools Message API
  slug: d-tools-message-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Opportunities API from D-Tools — 4 operation(s) for opportunities.
  name: D-Tools Opportunities API
  slug: d-tools-opportunities-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Products API from D-Tools — 5 operation(s) for products.
  name: D-Tools Products API
  slug: d-tools-products-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Projects API from D-Tools — 3 operation(s) for projects.
  name: D-Tools Projects API
  slug: d-tools-projects-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to update a client list to a SI user.
  name: D-Tools Publish Clients API
  slug: d-tools-publishclients-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to publish a product catalog to a SI user.
  name: D-Tools Publish Product Catalogs API
  slug: d-tools-publishproductcatalogs-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to publish or update a project to a SI user.
  name: D-Tools Publish Projects API
  slug: d-tools-publishprojects-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to publish a service order to a SI user.
  name: D-Tools Publish Service Orders API
  slug: d-tools-publishserviceorders-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to publish a task to a SI user.
  name: D-Tools Publish Tasks API
  slug: d-tools-publishtasks-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to publish a time sheet to a SI user.
  name: D-Tools Publish Time Sheets API
  slug: d-tools-publishtimesheets-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to update a vendor list to a SI user. d
  name: D-Tools Publish Vendors API
  slug: d-tools-publishvendors-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Quotes API from D-Tools — 2 operation(s) for quotes.
  name: D-Tools Quotes API
  slug: d-tools-quotes-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The ServiceContracts API from D-Tools — 2 operation(s) for servicecontracts.
  name: D-Tools Service Contracts API
  slug: d-tools-servicecontracts-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to clients published by SI users.
  name: D-Tools Subscribe Clients API
  slug: d-tools-subscribeclients-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to partial projects published by SI users.
  name: D-Tools Subscribe Partial Projects API
  slug: d-tools-subscribepartialprojects-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to product catalogs published by SI users.
  name: D-Tools Subscribe Product Catalogs API
  slug: d-tools-subscribeproductcatalogs-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to projects and change orders published by SI users.
  name: D-Tools Subscribe Projects API
  slug: d-tools-subscribeprojects-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to Purchase orders published by SI users.
  name: D-Tools Subscribe Purchase Order API
  slug: d-tools-subscribepurchaseorder-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to Service orders published by SI users.
  name: D-Tools Subscribe Service Order API
  slug: d-tools-subscribeserviceorder-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to Service plan published by SI users.
  name: D-Tools Subscribe Service Plan API
  slug: d-tools-subscribeserviceplan-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to Tasks published by SI users.
  name: D-Tools Subscribe Task API
  slug: d-tools-subscribetask-api
- baseURL: https://api.d-tools.com/si
  baseurl_source: contract
  description: Allows an integration to subscribe to Time sheets published by SI users.
  name: D-Tools Subscribe Time Sheet API
  slug: d-tools-subscribetimesheet-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Change Orders API from D-Tools — 2 operation(s) for change orders.
  name: D-Tools Change Orders API
  slug: d-tools-change-orders-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Purchase Orders API from D-Tools — 2 operation(s) for purchase orders.
  name: D-Tools Purchase Orders API
  slug: d-tools-purchase-orders-api
- baseURL: https://dtcloudapi.d-tools.cloud
  baseurl_source: declared
  description: The Time Entries API from D-Tools — 1 operation(s) for time entries.
  name: D-Tools Time Entries API
  slug: d-tools-time-entries-api
artifact_total: 40
asyncapis:
- description: ''
  name: D Tools Cloud Webhooks
  slug: d-tools-cloud-webhooks
collections:
- collection_type: open
  name: D-Tools Cloud API
  slug: open-d-tools-cloud-api
- collection_type: open
  name: D-Tools SI API Documentation
  slug: open-d-tools-si-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.d-tools.com/resource-center
- group: company
  title: ''
  type: BlogRSS
  url: https://www.d-tools.com/resource-center/rss.xml
- group: other
  href: https://artifacts.apis.io/d-tools/capabilities/d-tools-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/d-tools-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/d-tools/overlays/d-tools-cloud-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/d-tools-cloud-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/d-tools/overlays/d-tools-si-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/d-tools-si-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/d-tools/security/d-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/d-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.d-tools.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.d-tools.cloud/en/collections/7640732-cloud-api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://dtcloudapi.d-tools.cloud/apidocs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.d-tools.cloud/en/articles/9344578-best-practices-for-developing-api-integrations
- group: operate
  title: ''
  type: Support
  url: https://www.d-tools.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.d-tools.cloud/en/
- group: company
  title: ''
  type: Blog
  url: https://www.d-tools.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.d-tools.cloud/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.d-tools.com/cloud-pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.d-tools.com/cloud-free-trial
- group: start
  title: ''
  type: Login
  url: https://d-tools.cloud/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.d-tools.com/d-tools-software-terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.d-tools.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.d-tools.cloud/
- group: build
  title: ''
  type: Postman
  url: https://docs.d-tools.cloud/en/articles/8756124-using-postman-to-test-api-responses
- group: design
  href: https://artifacts.apis.io/d-tools/asyncapi/d-tools-cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/d-tools-cloud-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/d-tools/llms/d-tools-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/d-tools-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/d-tools/authentication/d-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/d-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/d-tools/errors/d-tools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/d-tools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/d-tools/conventions/d-tools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/d-tools-conventions.yml
- group: design
  href: https://artifacts.apis.io/d-tools/lifecycle/d-tools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/d-tools-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/d-tools/changelog/d-tools-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/d-tools-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/d-tools/plans/d-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/d-tools-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/d-tools/rate-limits/d-tools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/d-tools-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/d-tools/conformance/d-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/d-tools-conformance.yml
- group: design
  href: https://artifacts.apis.io/d-tools/data-model/d-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/d-tools-data-model.yml
- group: agent
  href: https://artifacts.apis.io/d-tools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/d-tools/terms/d-tools-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/d-tools-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/d-tools/privacy/d-tools-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/d-tools-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/d-tools/eligibility/d-tools-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/d-tools-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/d-tools/ai-preferences/d-tools-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/d-tools-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/d-tools/data-license/d-tools-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/d-tools-data-license.yml
created: '2026-08-11'
description: 'D-Tools Inc. builds estimation, system design, project management and field-service software for audio-visual, low-voltage, security and systems-integration contractors. Two products carry two distinct public APIs. D-Tools Cloud is the web-native platform, and its REST API (dtcloudapi.d-tools.cloud) exposes Clients, Products, Opportunities, Quotes, Projects, Change Orders, Purchase Orders, Service Contracts, Files and Time Entries with documented rate limits, webhooks and a downloadable Postman collection. D-Tools System Integrator (SI) is the on-premises/hosted Windows product; because SI itself has no directly reachable API, D-Tools operates a cloud middleware queue at api.d-tools.com/si where third parties publish projects, change orders, tasks, service orders, purchase orders, time sheets, product catalogs, clients and vendors to an SI user and subscribe to what that SI user exports. Both APIs publish machine-readable specifications: OpenAPI 3.1.1 for SI and OpenAPI 3.0.4
  for Cloud.'
finops:
- has_sources: true
  method: derived
  name: D-Tools Finops
  primary_unit: add-on
  service_category: ''
  slug: d-tools-finops
  template: false
image: https://www.d-tools.com/hubfs/D__only_PNG.png
layout: provider
modified: '2026-10-06'
name: D-Tools
nav: Providers
network: true
overview: 'D-Tools publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Clients API, Files API, Message API, and 24 more. Tagged areas include AV Integration, Systems Integration, Project Management, Estimation, and Quoting.


  The D-Tools catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  D-Tools'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 31 more developer resources.'
plans:
- name: D-Tools Plans Pricing
  plan_count: 8
  slug: d-tools-plans-pricing
- name: D-Tools Price Estimates
  plan_count: 0
  slug: d-tools-price-estimates
random_paper: 4
rate_limits:
- limit_count: 2
  name: D-Tools Rate Limits
  slug: d-tools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: D-Tools API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: d-tools-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.97
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 60.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/d-tools/d-tools-2026-08-17T080847.png
security:
- kind: authentication
  name: D-Tools Authentication
  slug: d-tools-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: D-Tools Domain Security
  slug: d-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: d-tools-publish-a-project-to-si
  slug: d-tools-publish-a-project-to-si
- name: d-tools-subscribe-and-acknowledge-si-exports
  slug: d-tools-subscribe-and-acknowledge-si-exports
- name: d-tools-sync-cloud-clients-and-opportunities
  slug: d-tools-sync-cloud-clients-and-opportunities
slug: d-tools
tags:
- AV Integration
- Systems Integration
- Project Management
- Estimation
- Quoting
- Field Service Management
- Construction Technology
- Low Voltage
- Product Catalog
- ERP Integration
- Vertical SaaS
website: https://www.d-tools.com/
---
