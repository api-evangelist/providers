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
    agent_skills: verified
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: PolyAPI Agentic Access
  operation_count: 49
  slug: polyapi-agentic-access
  summary_line: 49 operations · 29 acting
api_count: 1
apis:
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage API functions that wrap third-party API calls and are invoked through the PolyAPI gateway.
  name: PolyAPI API Functions API
  slug: polyapi-api-functions-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage AI assistants and conversations for AI-powered document assistance and discovery.
  name: PolyAPI Assistants API
  slug: polyapi-assistants-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage shared client functions that run wherever they are executed.
  name: PolyAPI Client Functions API
  slug: polyapi-client-functions-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage environments for organizing and deploying resources across development, staging, and production.
  name: PolyAPI Environments API
  slug: polyapi-environments-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage jobs that execute functions at a set time, interval, or CRON schedule.
  name: PolyAPI Jobs API
  slug: polyapi-jobs-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage shared JSON Schema definitions used to type events and application data.
  name: PolyAPI Schemas API
  slug: polyapi-schemas-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage Knative serverless functions that run in the PolyAPI cloud infrastructure.
  name: PolyAPI Server Functions API
  slug: polyapi-server-functions-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage triggers that connect cloud events to functions for event-driven execution.
  name: PolyAPI Triggers API
  slug: polyapi-triggers-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage variables and secrets that are stored securely and injected into functions at runtime.
  name: PolyAPI Variables API
  slug: polyapi-variables-api
- baseURL: https://na1.polyapi.io
  baseurl_source: spec
  description: Manage webhook endpoints that receive events via HTTP calls, with support for authentication and custom listeners.
  name: PolyAPI Webhooks API
  slug: polyapi-webhooks-api
artifact_total: 143
collections:
- collection_type: postman
  name: PolyAPI Platform API Functions API
  slug: postman-polyapi-api-functions-api
- collection_type: postman
  name: PolyAPI Platform API Functions Assistants API
  slug: postman-polyapi-assistants-api
- collection_type: postman
  name: PolyAPI Platform API Functions Client Functions API
  slug: postman-polyapi-client-functions-api
- collection_type: postman
  name: PolyAPI Platform API Functions Environments API
  slug: postman-polyapi-environments-api
- collection_type: postman
  name: PolyAPI Platform API Functions Jobs API
  slug: postman-polyapi-jobs-api
- collection_type: postman
  name: PolyAPI Platform API Functions Schemas API
  slug: postman-polyapi-schemas-api
- collection_type: postman
  name: PolyAPI Platform API Functions Server Functions API
  slug: postman-polyapi-server-functions-api
- collection_type: postman
  name: PolyAPI Platform API Functions Triggers API
  slug: postman-polyapi-triggers-api
- collection_type: postman
  name: PolyAPI Platform API Functions Variables API
  slug: postman-polyapi-variables-api
- collection_type: postman
  name: PolyAPI Platform API Functions Webhooks API
  slug: postman-polyapi-webhooks-api
- collection_type: open
  name: PolyAPI Platform API Functions API
  slug: open-polyapi-api-functions-api
- collection_type: open
  name: PolyAPI Platform API Functions Assistants API
  slug: open-polyapi-assistants-api
- collection_type: open
  name: PolyAPI Platform API Functions Client Functions API
  slug: open-polyapi-client-functions-api
- collection_type: open
  name: PolyAPI Platform API Functions Environments API
  slug: open-polyapi-environments-api
- collection_type: open
  name: PolyAPI Platform API Functions Jobs API
  slug: open-polyapi-jobs-api
- collection_type: open
  name: PolyAPI Platform API
  slug: open-polyapi-platform
- collection_type: open
  name: PolyAPI Platform API Functions Schemas API
  slug: open-polyapi-schemas-api
- collection_type: open
  name: PolyAPI Platform API Functions Server Functions API
  slug: open-polyapi-server-functions-api
- collection_type: open
  name: PolyAPI Platform API Functions Triggers API
  slug: open-polyapi-triggers-api
- collection_type: open
  name: PolyAPI Platform API Functions Variables API
  slug: open-polyapi-variables-api
- collection_type: open
  name: PolyAPI Platform API Functions Webhooks API
  slug: open-polyapi-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/polyapi/capabilities/polyapi-capability-edges.yml
  title: PolyAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/polyapi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/polyapi/plans/polyapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polyapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/polyapi/rate-limits/polyapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polyapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polyapi/finops/polyapi-finops.yml
  title: ''
  type: FinOps
  url: finops/polyapi-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/polyapi/overview
- group: agent
  href: https://artifacts.apis.io/polyapi/agentic-access/polyapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polyapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polyapi/security/polyapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polyapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/polyapi/authentication/polyapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polyapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polyapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/poly-api
- group: company
  title: PolyAPI - Modern Enterprise Middleware
  type: Website
  url: https://polyapi.io/
- group: commercial
  title: PolyAPI - Modern Enterprise Middleware
  type: Pricing
  url: https://polyapi.io/#pricing
- group: operate
  title: The Poly Platform - PolyAPI
  type: RoadMap
  url: https://polyapi.io/platform/#roadmap
- group: operate
  title: System Status - PolyAPI
  type: StatusPage
  url: https://polyapi.io/platform/system-status/
- group: other
  title: Case Studies - PolyAPI
  type: CaseStudies
  url: https://polyapi.io/solutions/case-studies/
- group: operate
  title: Release Notes - PolyAPI
  type: ChangeLog
  url: https://polyapi.io/learn-more/release-notes/
- group: docs
  title: PolyAPI documentation
  type: Documentation
  url: https://docs.polyapi.io/
- group: build
  title: Generated SDKs - PolyAPI documentation
  type: SDKs
  url: https://docs.polyapi.io/generated_sdks/index.html
- group: auth
  title: Authentication - PolyAPI documentation
  type: Authentication
  url: https://docs.polyapi.io/authentication/index.html
- group: design
  title: Webhooks - PolyAPI documentation
  type: Webhooks
  url: https://docs.polyapi.io/webhooks/index.html
- group: docs
  title: Schemas - PolyAPI documentation
  type: Schema
  url: https://docs.polyapi.io/schemas/index.html
- group: other
  title: Snippets - PolyAPI documentation
  type: Snippets
  url: https://docs.polyapi.io/snippets/index.html
- group: other
  title: Environments - PolyAPI documentation
  type: Environments
  url: https://docs.polyapi.io/environments/index.html
- group: design
  title: Versions - PolyAPI documentation
  type: Versioning
  url: https://docs.polyapi.io/versions.html
- group: start
  title: Quickstart - PolyAPI documentation
  type: GettingStarted
  url: https://docs.polyapi.io/quickstart.html
- group: learn
  title: Videos - PolyAPI
  type: Videos
  url: https://polyapi.io/learn-more/videos/
- group: other
  title: White Papers - PolyAPI
  type: WhitePapers
  url: https://polyapi.io/learn-more/white-papers/
- group: company
  title: Blog - PolyAPI
  type: Blog
  url: https://polyapi.io/learn-more/blog/
- group: company
  title: Investors & Partners - PolyAPI
  type: Partners
  url: https://polyapi.io/about-us/investors-partners/#partners
- group: start
  title: Login To Poly - PolyAPI
  type: Login
  url: https://na1.polyapi.io/canopy/polyui/login
- group: start
  title: Sign Up For Poly - PolyAPI
  type: Signup
  url: https://na1.polyapi.io/canopy/polyui/signup
- group: agent
  title: ''
  type: LlmsText
  url: https://na1.polyapi.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/polyapi/poly-skills
created: '2025-06-05T00:00:00.000Z'
description: Poly, built using cutting-edge AI and Kubernetes-native technology, accelerates development and simplifies the operation of integrations, orchestrations, and microservices with TypeScript, Python, Java, and C.
features:
- name: Catalog
- name: Devleopment
- name: Operations
- name: Integrations
- name: Microservices
- name: Orchestrations
- name: Event Management
- name: Generate Documentation
- name: Observe in Postman
- name: Ingest OpenAPI
- name: Generate Schema
- name: Generate Functions
- name: Intellisense
- name: Type Safety
- name: Credital Management
- name: Secrets Vault
- name: GitHub Copilot
- name: Generate Code Examples
- name: Logs
- name: Dashboards
- name: Error Handling
- name: Even tStreaming
- name: Activity History
- name: Smarter Python Integrations that Help You Process Data Faster
- name: Tooltips, Date Pickers, Smarter 404s
- name: Function Owners and States
- name: Improved Search for API Functions in PolyAPI
- name: New Tixr API Operations Now Available in PolyAPI
- name: Schema Injection for Smarter Code Suggestions
- name: Function Replication Now Includes Schemas
- name: Python Snippets in PolyAPI
- name: Schema References and Visibility
- name: Improving Server Function Wakeup Speed
- name: Single Sign-On (SSO)
- name: Tooltips for Canopy Applications
- name: Clickable Poly Tree Links for Public Functions
- name: API Keys Post Expiration Window
- name: Function Lifecycle States
- name: OAS Training HostUrl Improvements
- name: Unique Variable IDs Introduced
- name: System Health Status Page
- name: Environment-Level Applications
- name: Accelerate Your Mews Integration
- name: Environment Contexts and Names
- name: Public API Function Replication
- name: Enhance Your Salesforce Marketing Cloud Workflows
- name: API Key Expiry and Rotation
- name: Empowering API Developers with AI-Powered Document Assistance
- name: Variables and Triggers in Activity History
- name: Project Glide Support for Python
- name: Webhook Triggering Params Parsing
- name: GitLab Support
- name: SFX Execution Key (TS)
- name: Configuring Error Handlers
- name: Enhanced Schema Management and Reusability
- name: ContextName, An Important Keystone Attribute
- name: Fine-Grained Admin Permissions
- name: Reusable Schema Models in Node
- name: PolyAPI integration with Zoom
- name: Node Improvements
- name: PolyAPIs Canopy Experience
- name: Shared Metrics
- name: Using PolyAPIs Postman Collection
- name: Magic UI Configuration with Canopy
- name: Function Invocation via UI
- name: Function Code Copying
- name: Function Replication
- name: Error Events to Server Function Triggers
finops:
- has_sources: false
  method: generated
  name: PolyAPI Finops
  primary_unit: request
  service_category: API
  slug: polyapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polyapi.png
json_schemas:
- name: PolyAPI API Function
  property_count: 14
  slug: api-function
- name: PolyAPI Assistant Conversation
  property_count: 5
  slug: assistant
- name: PolyAPI Client Function
  property_count: 11
  slug: client-function
- name: PolyAPI Environment
  property_count: 6
  slug: environment
- name: PolyAPI Job
  property_count: 11
  slug: job
- name: PolyAPI Schema
  property_count: 8
  slug: schema
- name: PolyAPI Server Function
  property_count: 12
  slug: server-function
- name: PolyAPI Trigger
  property_count: 10
  slug: trigger
- name: PolyAPI Variable
  property_count: 9
  slug: variable
- name: PolyAPI Webhook
  property_count: 9
  slug: webhook
jsonld:
- class_count: 0
  name: Polyapi Context
  property_count: 10
  slug: polyapi-context
layout: provider
modified: '2026-05-19'
name: PolyAPI
nav: Providers
network: true
overview: 'PolyAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API Functions API, Assistants API, Client Functions API, and 7 more. Tagged areas include Integration, Microservices, Middleware, Orchestration, and Pro-Code-API-Composition.


  The PolyAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PolyAPI''s developer surface includes authentication, pricing, changelog, documentation, getting-started guide, engineering blog, signup flow, and 26 more developer resources.'
plans:
- name: PolyAPI Plans Pricing
  plan_count: 3
  slug: polyapi-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: PolyAPI Rate Limits
  slug: polyapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PolyAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: polyapi-jsonschema-spectral-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.03
  coverage:
    artifact_dirs: 24
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 67.7
    developer_ergonomics: 49.3
    discoverability: 64.3
    operational_transparency: 52.4
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polyapi/polyapi-2026-06-20T191900.png
security:
- kind: authentication
  name: PolyAPI Authentication
  slug: polyapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PolyAPI Domain Security
  slug: polyapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polyapi
tags:
- Integration
- Microservices
- Middleware
- Orchestration
- Pro-Code-API-Composition
use_cases:
- name: Service Development
- name: Operational Applications
- name: Workflow Automation
- name: Vendor Management
- name: Partner Enablement
- name: Generate SDKs
- name: Monitor Usage & Issues
- name: AI Powered Discovery
- name: Service Development
- name: Enable Development
- name: Orchestrate Anything
- name: Easy & Secure Access
- name: Operational Applications
- name: Function-Driven UI
- name: Data & Actions
- name: Easy & Secure Access
- name: Custom Tables
- name: Store references and operational
- name: Workflow Automation
- name: Receive or Pull Data
- name: Transform & Route
- name: Easy & Secure Access
- name: Vendor Management
- name: Common Interfaces
- name: Decouple & Transform
- name: Vendor Monitoring
website: https://polyapi.io/
---
