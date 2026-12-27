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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Bubble Agentic Access
  operation_count: 8
  slug: bubble-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 1
apis:
- baseURL: https://{appname}.bubbleapps.io/api/1.1
  baseurl_source: declared
  description: Server-side and client-side action functions invoked by Bubble workflows.
  name: Bubble Action API
  phrasing_intents:
  - id: invokeServerAction
    intent: Run a server-side action
    question: How do I call a server-side action from a plugin?
  - id: invokeClientAction
    intent: Run a client-side action
    question: Can a client-side action manipulate the DOM?
  phrasing_ops: 2
  slug: bubble-action-api
- baseURL: https://{appname}.bubbleapps.io/api/1.1
  baseurl_source: declared
  description: Helpers exposed on the runtime context object.
  name: Bubble Context API
  phrasing_intents:
  - id: contextAsync
    intent: Run an asynchronous operation
    question: How do I wrap a long-running async operation in a server action?
  - id: contextRequest
    intent: Make an outbound HTTP request
    question: How do I call an external API from a server-side action?
  phrasing_ops: 2
  slug: bubble-context-api
- baseURL: https://{appname}.bubbleapps.io/api/1.1
  baseurl_source: declared
  description: Visual element lifecycle hooks invoked by the Bubble page renderer.
  name: Bubble Element API
  phrasing_intents:
  - id: initializeElement
    intent: Initialize a custom element
    question: How do I set up a custom element's DOM and state when it loads?
  - id: updateElement
    intent: Update a custom element's properties
    question: How does a custom element react when its bound properties change?
  phrasing_ops: 2
  slug: bubble-element-api
- baseURL: https://{appname}.bubbleapps.io/api/1.1
  baseurl_source: declared
  description: Database object accessors exposed to plugin code.
  name: Bubble Thing API
  phrasing_intents:
  - id: getThingById
    intent: Look up one database object by id
    question: How do I fetch a single database object by its id?
  - id: getThingsById
    intent: Look up several database objects by id
    question: How do I fetch a batch of database objects by id?
  phrasing_ops: 2
  slug: bubble-thing-api
arazzos:
- description: Bulk create many records of a data type, then search the type to verify they landed.
  name: Bubble Bulk Create Then Search
  slug: bubble-bulk-create-then-search-workflow
- description: Create a single record of a data type and read it back to confirm it persisted.
  name: Bubble Create and Verify a Thing
  slug: bubble-create-and-get-thing-workflow
- description: Create a record via the Data API, then trigger a backend workflow that processes it.
  name: Bubble Create a Thing Then Trigger a Backend Workflow
  slug: bubble-create-thing-then-trigger-workflow-workflow
- description: Read the Data API metadata to discover exposed types, then search one of them.
  name: Bubble Discover Data Types Then Search
  slug: bubble-discover-types-then-search-workflow
- description: Read a record by id to confirm it exists, then fully replace it with a new object.
  name: Bubble Get Then Replace a Thing
  slug: bubble-get-then-replace-thing-workflow
- description: Run the one-time detection call for a backend workflow, then trigger it with the same parameters.
  name: Bubble Initialize Then Trigger a Backend Workflow
  slug: bubble-initialize-then-trigger-workflow-workflow
- description: Search a data type for a record matching a constraint and delete the first match.
  name: Bubble Search Then Delete a Thing
  slug: bubble-search-then-delete-thing-workflow
- description: Search a data type for a record matching a constraint and modify the first match.
  name: Bubble Search Then Update a Thing
  slug: bubble-search-then-update-thing-workflow
- description: Trigger a backend workflow and record its result by creating a record via the Data API.
  name: Bubble Trigger a Workflow Then Log a Thing
  slug: bubble-trigger-workflow-then-log-thing-workflow
- description: Find a record by a key field and update it if it exists, otherwise create it.
  name: Bubble Upsert a Thing
  slug: bubble-upsert-thing-workflow
artifact_total: 80
collections:
- collection_type: postman
  name: Bubble Data API
  slug: postman-bubble-data-api
- collection_type: postman
  name: Bubble Plugin API
  slug: postman-bubble-plugin-api
- collection_type: postman
  name: Bubble Workflow API
  slug: postman-bubble-workflow-api
- collection_type: open
  name: Bubble Data Action API
  slug: open-bubble-action-api
- collection_type: open
  name: Bubble Data Action Context API
  slug: open-bubble-context-api
- collection_type: open
  name: Bubble Action Data API
  slug: open-bubble-data-api
- collection_type: open
  name: Bubble Data Action Element API
  slug: open-bubble-element-api
- collection_type: open
  name: Bubble Plugin API
  slug: open-bubble-plugin-api
- collection_type: open
  name: Bubble Data Action Thing API
  slug: open-bubble-thing-api
- collection_type: open
  name: Bubble Data Action Workflow API
  slug: open-bubble-workflow-api
common:
- group: agent
  href: https://artifacts.apis.io/bubble/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bubble.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bubble.io/privacy
- group: design
  href: https://artifacts.apis.io/bubble/rules/bubble-rules.yml
  title: ''
  type: Spectral
  url: rules/bubble-rules.yml
- group: design
  href: https://artifacts.apis.io/bubble/rules/bubble-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bubble-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bubble/data-model/bubble-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bubble-data-model.yml
- group: design
  href: https://artifacts.apis.io/bubble/conformance/bubble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bubble-conformance.yml
- group: other
  href: https://artifacts.apis.io/bubble/overlays/bubble-action-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bubble-action-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bubble/llms/bubble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bubble-llms.txt
- group: agent
  href: https://artifacts.apis.io/bubble/well-known/bubble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bubble-well-known.yml
- group: other
  href: https://artifacts.apis.io/bubble/hosts/bubble-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bubble-hosts.yml
- group: build
  href: https://artifacts.apis.io/bubble/integrations/bubble-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bubble-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bubble/vendors/bubble-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bubble-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://bubble.io
- group: operate
  title: ''
  type: Forums
  url: https://forum.bubble.io
- group: agent
  href: https://artifacts.apis.io/bubble/agentic-access/bubble-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bubble-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bubble/security/bubble-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bubble-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bubble/security/bubble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bubble-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bubble/authentication/bubble-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bubble-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bubble/overview
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-bulk-create-then-search-workflow.yml
  title: Bubble Bulk Create Then Search
  type: Arazzo
  url: arazzo/bubble-bulk-create-then-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-create-and-get-thing-workflow.yml
  title: Bubble Create and Verify a Thing
  type: Arazzo
  url: arazzo/bubble-create-and-get-thing-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-create-thing-then-trigger-workflow-workflow.yml
  title: Bubble Create a Thing Then Trigger a Backend Workflow
  type: Arazzo
  url: arazzo/bubble-create-thing-then-trigger-workflow-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-discover-types-then-search-workflow.yml
  title: Bubble Discover Data Types Then Search
  type: Arazzo
  url: arazzo/bubble-discover-types-then-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-get-then-replace-thing-workflow.yml
  title: Bubble Get Then Replace a Thing
  type: Arazzo
  url: arazzo/bubble-get-then-replace-thing-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-initialize-then-trigger-workflow-workflow.yml
  title: Bubble Initialize Then Trigger a Backend Workflow
  type: Arazzo
  url: arazzo/bubble-initialize-then-trigger-workflow-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-search-then-delete-thing-workflow.yml
  title: Bubble Search Then Delete a Thing
  type: Arazzo
  url: arazzo/bubble-search-then-delete-thing-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-search-then-update-thing-workflow.yml
  title: Bubble Search Then Update a Thing
  type: Arazzo
  url: arazzo/bubble-search-then-update-thing-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-trigger-workflow-then-log-thing-workflow.yml
  title: Bubble Trigger a Workflow Then Log a Thing
  type: Arazzo
  url: arazzo/bubble-trigger-workflow-then-log-thing-workflow.yml
- group: design
  href: https://artifacts.apis.io/bubble/arazzo/bubble-upsert-thing-workflow.yml
  title: Bubble Upsert a Thing
  type: Arazzo
  url: arazzo/bubble-upsert-thing-workflow.yml
- group: docs
  title: ''
  type: Documentation
  url: https://manual.bubble.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://manual.bubble.io/getting-started.md
- group: docs
  title: ''
  type: APIReference
  url: https://manual.bubble.io/core-resources/api.md
- group: auth
  title: ''
  type: Authentication
  url: https://manual.bubble.io/help-guides/integrations/api/the-bubble-api/authentication/how-to-authenticate.md
- group: commercial
  title: ''
  type: Pricing
  url: https://bubble.io/pricing
- group: commercial
  href: https://artifacts.apis.io/bubble/plans/bubble-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bubble-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bubble/rate-limits/bubble-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bubble-rate-limits.yml
- group: commercial
  title: ''
  type: Plans
  url: https://manual.bubble.io/account-and-marketplace/account-and-billing/pricing-plans.md
- group: start
  title: ''
  type: Login
  url: https://bubble.io/login
- group: start
  title: ''
  type: Portal
  url: https://bubble.io/
- group: other
  title: ''
  type: Marketplace
  url: https://bubble.io/plugins
- group: other
  title: ''
  type: Customers
  url: https://bubble.io/showcase
- group: other
  title: ''
  type: Showcase
  url: https://bubble.io/showcase
- group: company
  title: ''
  type: Blog
  url: https://bubble.io/blog
- group: operate
  title: ''
  type: Support
  url: https://bubble.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://bubble.io/release-notes
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://bubble.io/release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bubble.io/
- group: auth
  title: ''
  type: Compliance
  url: https://manual.bubble.io/help-guides/security.md
- group: auth
  title: ''
  type: Security
  url: https://manual.bubble.io/help-guides/security/api-security.md
- group: other
  title: ''
  type: Glossary
  url: https://manual.bubble.io/glossary.md
- group: learn
  title: ''
  type: Academy
  url: https://bubble.io/academy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Bubble
- group: other
  title: ''
  type: X
  url: https://twitter.com/bubble
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bubble-group
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bubblegroup
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://manual.bubble.io/
- group: design
  href: https://artifacts.apis.io/bubble/json-ld/bubble-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bubble-context.jsonld
- group: design
  href: https://artifacts.apis.io/bubble/rules/bubble-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bubble-rules.yml
- group: design
  href: https://artifacts.apis.io/bubble/vocabulary/bubble-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bubble-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/bubble/examples/bubble-data-search-example.json
  title: ''
  type: Examples
  url: examples/bubble-data-search-example.json
- group: build
  href: https://artifacts.apis.io/bubble/examples/bubble-data-create-example.json
  title: ''
  type: Examples
  url: examples/bubble-data-create-example.json
- group: build
  href: https://artifacts.apis.io/bubble/examples/bubble-data-modify-example.json
  title: ''
  type: Examples
  url: examples/bubble-data-modify-example.json
- group: build
  href: https://artifacts.apis.io/bubble/examples/bubble-data-bulk-create-example.json
  title: ''
  type: Examples
  url: examples/bubble-data-bulk-create-example.json
- group: build
  href: https://artifacts.apis.io/bubble/examples/bubble-workflow-trigger-example.json
  title: ''
  type: Examples
  url: examples/bubble-workflow-trigger-example.json
- group: commercial
  href: https://artifacts.apis.io/bubble/finops/bubble-finops.yml
  title: ''
  type: FinOps
  url: finops/bubble-finops.yml
- group: other
  href: https://artifacts.apis.io/bubble/compliance/bubble-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bubble-compliance.yml
coverage:
  checked: '2026-12-07'
  detail: Documentation is rendered via JavaScript on manual.bubble.io, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://manual.bubble.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-06'
description: Bubble is a no-code application development platform that lets builders ship full-stack web and mobile apps without writing code. Bubble exposes three developer APIs — the Data API for CRUD against the app database, the Workflow API for triggering backend automations, and a JavaScript Plugin API for extending the platform with custom actions and elements. Server-side consumption is metered in Workload Units (WU) bundled into a tiered subscription (Free, Starter, Growth, Team, Enterprise) with overage pricing for additional WU and storage.
examples:
- key_count: 2
  name: Bubble Data Bulk Create Example
  slug: bubble-data-bulk-create-example
- key_count: 2
  name: Bubble Data Create Example
  slug: bubble-data-create-example
- key_count: 2
  name: Bubble Data Modify Example
  slug: bubble-data-modify-example
- key_count: 2
  name: Bubble Data Search Example
  slug: bubble-data-search-example
- key_count: 2
  name: Bubble Workflow Trigger Example
  slug: bubble-workflow-trigger-example
features:
- description: Drag-and-drop application designer with responsive layouts and reusable element groups.
  name: Visual Editor
- description: Type-safe app database with privacy rules, search constraints, and Data API exposure.
  name: Built-In Database
- description: Server-side automation engine with scheduling, recurring events, and webhook triggers.
  name: Backend Workflows
- description: Public catalog of plugins exposing custom actions, elements, and integrations to Bubble apps.
  name: Plugin Marketplace
- description: Built-in HTTP client for calling external REST APIs from Bubble workflows and elements.
  name: API Connector
- description: Connect a custom domain on paid plans, with automatic SSL.
  name: Custom Domains
- description: Editor-level version control with branches and rollback (Growth, Team, Enterprise).
  name: Version Control
- description: Real-time visibility into Workload Unit consumption per activity, page, and workflow.
  name: Workload Dashboard
- description: Native iOS and Android builds via the Mobile add-on bundles.
  name: Mobile Builds
- description: Multiple editors and multi-app dashboards for agencies and teams.
  name: Multi-App Editing
finops:
- has_sources: true
  method: derived
  name: Bubble Finops
  primary_unit: project
  service_category: ''
  slug: bubble-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bubble.png
integrations:
- description: Built-in Stripe plugin for payments, subscriptions, and Connect.
  name: Stripe
- description: Transactional and marketing email via the SendGrid plugin.
  name: SendGrid
- description: SMS and programmable voice via the Twilio plugin.
  name: Twilio
- description: Maps, OAuth, Calendar, Sheets, and Drive integrations via plugins.
  name: Google APIs
- description: S3 file storage, Lambda, and SES integrations.
  name: AWS
- description: Hosted search backed by Algolia for high-volume Bubble data.
  name: Algolia
- description: Bubble Workflow API endpoints triggered by Zapier zaps.
  name: Zapier
- description: Bubble Workflow API endpoints triggered by Make scenarios.
  name: Make (Integromat)
- description: AI-powered features via OpenAI plugin actions.
  name: OpenAI
- description: Outbound notifications and inbound webhooks for team collaboration.
  name: Slack
json_schemas:
- name: ActionProperties
  property_count: 0
  slug: bubble-action-properties
- name: BubbleList
  property_count: 3
  slug: bubble-bubble-list
- name: BubbleThing
  property_count: 4
  slug: bubble-bubble-thing
- name: ClientContext
  property_count: 0
  slug: bubble-client-context
- name: Bubble Data Search Response
  property_count: 1
  slug: bubble-data-search-response
- name: Bubble Data Thing
  property_count: 5
  slug: bubble-data-thing
- name: ElementInstance
  property_count: 0
  slug: bubble-element-instance
- name: Bubble API Error
  property_count: 2
  slug: bubble-error
- name: ServerContext
  property_count: 7
  slug: bubble-server-context
- name: Bubble Workflow Response
  property_count: 2
  slug: bubble-workflow-response
jsonld:
- class_count: 24
  name: Bubble Context
  property_count: 7
  slug: bubble-context
layout: provider
modified: '2026-05-19'
name: Bubble
nav: Providers
network: true
overview: 'Bubble publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Action API, Context API, Element API, and 1 more. Tagged areas include No-Code, Application Platform, Database, Workflow Automation, and Plugins.


  The Bubble catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Bubble''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, developer portal, engineering blog, and 60 more developer resources.'
plans:
- name: Bubble Plans Pricing
  plan_count: 6
  slug: bubble-plans-pricing
- name: Bubble Price Estimates
  plan_count: 0
  slug: bubble-price-estimates
random_paper: 20
rate_limits:
- limit_count: 12
  name: Bubble Rate Limits
  slug: bubble-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bubble — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bubble-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bubble API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 6
  slug: bubble-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.7
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 45.5
    contract_quality: 60.2
    developer_ergonomics: 63.3
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bubble/bubble-2026-06-20T173737.png
security:
- kind: authentication
  name: Bubble Authentication
  slug: bubble-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bubble Domain Security
  slug: bubble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bubble Trust Center
  slug: bubble-trust-center
  summary_line: SOC 2, GDPR
slug: bubble
solutions:
- description: Ship a SaaS or marketplace MVP without hiring engineers; iterate with users in real time.
  name: For Founders
- description: White-label client apps with multi-app editor, version control, and sub-app architecture.
  name: For Agencies
- description: Dedicated infrastructure, SSO, custom rate limits, advanced security, and SLA-backed support.
  name: For Enterprise
- description: Build and publish plugins to the marketplace; extend Bubble apps with custom JavaScript actions and elements.
  name: For Developers
tags:
- No-Code
- Application Platform
- Database
- Workflow Automation
- Plugins
use_cases:
- description: Build admin dashboards, CRM panels, and operations consoles without engineering headcount.
  name: Internal Tools
- description: Two-sided marketplace MVPs with user roles, listings, search, and payments.
  name: Marketplaces
- description: Subscription-billed SaaS products with multi-tenant data, auth, and Stripe integration.
  name: SaaS MVPs
- description: Use a Bubble app as a managed backend for separately built mobile or web clients.
  name: Headless Backend
- description: Webhook ingestion and back-office automation triggered from third-party tools.
  name: Internal API Integrations
- description: Authenticated portals with privacy-rule-controlled data access and document upload.
  name: Customer Portals
website: https://bubble.io
---
