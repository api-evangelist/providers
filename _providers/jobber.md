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
  band_gated_from: agent-native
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
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Jobber Agentic Access
  operation_count: 1
  slug: jobber-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.getjobber.com
  baseurl_source: declared
  description: The Graph QL API from Jobber, for graph ql.
  name: Jobber Graph QL API
  phrasing_intents:
  - id: executeGraphQLQuery
    intent: Run a GraphQL query or mutation
    question: How do I run a GraphQL query against the Jobber Developer API?
  phrasing_ops: 1
  slug: jobber-graph-ql-api
artifact_total: 58
collections:
- collection_type: open
  name: Jobber Developer API
  slug: open-jobber-developer-api
- collection_type: open
  name: Jobber Developer GraphQL API
  slug: open-jobber-graphql-api
common:
- group: design
  href: https://artifacts.apis.io/jobber/conventions/jobber-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobber-conventions.yml
- group: design
  href: https://artifacts.apis.io/jobber/lifecycle/jobber-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jobber-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jobber/rules/jobber-rules.yml
  title: ''
  type: Spectral
  url: rules/jobber-rules.yml
- group: design
  href: https://artifacts.apis.io/jobber/rules/jobber-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/jobber-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/jobber/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jobber/data-model/jobber-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobber-data-model.yml
- group: design
  href: https://artifacts.apis.io/jobber/errors/jobber-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobber-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobber/conformance/jobber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobber-conformance.yml
- group: other
  href: https://artifacts.apis.io/jobber/overlays/jobber-graph-ql-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jobber-graph-ql-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jobber/llms/jobber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobber-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobber/mcp/jobber-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobber-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobber/well-known/jobber-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobber-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobber/hosts/jobber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobber-hosts.yml
- group: build
  href: https://artifacts.apis.io/jobber/integrations/jobber-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jobber-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jobber/vendors/jobber-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobber-vendors.yml
- group: build
  href: https://artifacts.apis.io/jobber/packages/jobber-packages.yml
  title: ''
  type: SDKs
  url: packages/jobber-packages.yml
- group: build
  href: https://artifacts.apis.io/jobber/packages/jobber-packages.yml
  title: ''
  type: Packages
  url: packages/jobber-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getjobber.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://www.getjobber.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getjobber.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.getjobber.com/about/media/
- group: start
  title: ''
  type: Login
  url: https://secure.getjobber.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.getjobber.com/about/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.getjobber.com/en/topics/get-started/
- group: company
  title: ''
  type: Website
  url: https://www.getjobber.com/
- group: agent
  href: https://artifacts.apis.io/jobber/agentic-access/jobber-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobber-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jobber/security/jobber-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobber-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobber/security/jobber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobber-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jobber/authentication/jobber-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobber-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://getjobber.com
- group: docs
  title: Jobber Developer Center
  type: Documentation
  url: https://developer.getjobber.com
- group: start
  title: Developer Center Signup
  type: Signup
  url: https://developer.getjobber.com/signup/
- group: start
  title: Jobber Login
  type: Console
  url: https://secure.getjobber.com/login
- group: start
  title: Jobber Trial Signup
  type: Signup
  url: https://getjobber.com/sign-up/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://getjobber.com/pricing/
- group: docs
  title: About Jobber
  type: Documentation
  url: https://getjobber.com/about/
- group: learn
  title: Jobber Academy
  type: Academy
  url: https://getjobber.com/academy/
- group: docs
  title: Masters of Home Service Podcast
  type: Documentation
  url: https://getjobber.com/podcast/
- group: build
  title: Free Tools
  type: Tools
  url: https://getjobber.com/free-tools/
- group: docs
  title: Jobber Grants
  type: Documentation
  url: https://getjobber.com/grants/
- group: docs
  title: Jobber Summit
  type: Documentation
  url: https://getjobber.com/summit/
- group: other
  title: Jobber App Marketplace
  type: Marketplace
  url: https://secure.getjobber.com/app_marketplace
- group: build
  title: GetJobber GitHub
  type: GitHubOrganization
  url: https://github.com/GetJobber
- group: build
  title: Jobber App Template (React)
  type: GitHubRepository
  url: https://github.com/GetJobber/Jobber-AppTemplate-React
- group: build
  title: Jobber App Template (Rails API)
  type: GitHubRepository
  url: https://github.com/GetJobber/Jobber-AppTemplate-RailsAPI
- group: other
  title: Jobber iOS App
  type: Application
  url: https://apps.apple.com/app/jobber-on-the-go/id577517234
- group: other
  title: Jobber Android App
  type: Application
  url: https://play.google.com/store/apps/details?id=com.getjobber.jobber
- group: operate
  title: API Support
  type: Support
  url: mailto:api-support@getjobber.com
- group: commercial
  href: https://artifacts.apis.io/jobber/plans/jobber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jobber/rate-limits/jobber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jobber-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jobber/finops/jobber-finops.yml
  title: ''
  type: FinOps
  url: finops/jobber-finops.yml
- group: design
  href: https://artifacts.apis.io/jobber/rules/jobber-rules.yml
  title: ''
  type: SpectralRules
  url: rules/jobber-rules.yml
- group: design
  href: https://artifacts.apis.io/jobber/vocabulary/jobber-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobber-vocabulary.yml
coverage:
  checked: '2026-12-09'
  detail: Documentation is available but no OpenAPI, GraphQL schema, or other machine‑readable contract could be retrieved.
  evidence:
  - status: 200
    url: https://developer.getjobber.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25T00:00:00.000Z'
description: Jobber is field service management software for home and commercial service businesses, serving 100,000+ businesses across more than 50 trade verticals (cleaning, HVAC, plumbing, electrical, landscaping, roofing, painting, handyman, and more). The platform covers the full service-delivery lifecycle — requests, assessments, quotes, scheduling, visits, time tracking, expenses, invoicing, payments, and reporting — with first-party iOS and Android apps for technicians. The Jobber Developer API is a single GraphQL endpoint at https://api.getjobber.com/api/graphql secured by OAuth 2.0, versioned by date via the X-JOBBER-GRAPHQL-VERSION header, and throttled by a leaky-bucket query-cost budget on top of a 2,500-requests / 5-minute DDoS guard. Third-party apps are published in the Jobber App Marketplace.
examples:
- key_count: 2
  name: Jobber Create Invoice Example
  slug: jobber-create-invoice-example
- key_count: 2
  name: Jobber List Jobs Example
  slug: jobber-list-jobs-example
features:
- description: Single endpoint at https://api.getjobber.com/api/graphql exposing every core Jobber resource for read and write.
  name: GraphQL Developer API
- description: App-based OAuth 2.0 with scoped access tokens managed via the Jobber Developer Center.
  name: OAuth 2.0 Authorization
- description: Requests pinned to a specific schema date via the X-JOBBER-GRAPHQL-VERSION header; breaking changes are published in the changelog.
  name: Date-based API Versioning
- description: Per-app/account point budget (default 10,000) restored at 500 points/sec; cost telemetry returned in extensions.cost.
  name: Leaky-Bucket Query Cost Throttling
- description: 2,500 requests per 5 minutes per app/account combination, separate from the cost budget.
  name: DDoS Request Guard
- description: Public catalog at apps.getjobber.com where third-party apps are published and installed by Jobber accounts.
  name: App Marketplace
- description: 90-day developer testing signup with special accounts for app development and validation.
  name: Developer Testing Accounts
- description: The Developer Center's Test in GraphiQL feature automates OAuth and issues 60-minute access tokens for ad-hoc queries.
  name: GraphiQL In Console
- description: Complete service-delivery lifecycle from request through invoicing modeled in the API.
  name: Quotes, Jobs, Visits, Invoices and Payments
- description: Account-level custom fields can be defined and attached to clients, properties, jobs, quotes, and invoices.
  name: Custom Field Configurations
- description: All Jobber GraphQL nodes use opaque Encoded IDs (EncodedId type) — required for cross-account safety.
  name: Encoded Global IDs
- description: First-party iOS (4.8 on the App Store) and Android (4.5 on Google Play) apps for technicians in the field.
  name: Mobile Apps (iOS / Android)
finops:
- has_sources: true
  method: derived
  name: Jobber Finops
  primary_unit: 1 user
  service_category: ''
  slug: jobber-finops
  template: false
graphqls:
- description: Jobber's Developer API is a GraphQL API for accessing and modifying data on Jobber accounts.
  name: Jobber GraphQL API
  slug: jobber-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jobber.png
integrations:
- description: Native two-way sync of clients, invoices, and payments (Connect plan and up).
  name: QuickBooks Online
- description: First-party card and ACH processing for invoices and deposits.
  name: Stripe / Jobber Payments
- description: Sync clients into Mailchimp audiences for marketing campaigns.
  name: Mailchimp
- description: No-code integration with 5,000+ apps via Zapier triggers and actions.
  name: Zapier
- description: Two-way sync of Jobber jobs and visits with Google Calendar.
  name: Google Calendar
- description: Automated review collection from completed jobs.
  name: NiceJob
- description: Working-capital financing surfaced through the Jobber dashboard.
  name: Fundbox / Jobber Capital
json_schemas:
- name: Jobber Client
  property_count: 15
  slug: jobber-client
- name: GraphQLRequest
  property_count: 3
  slug: jobber-graph-qlrequest
- name: GraphQLResponse
  property_count: 3
  slug: jobber-graph-qlresponse
- name: Jobber Invoice
  property_count: 12
  slug: jobber-invoice
- name: Jobber Job
  property_count: 17
  slug: jobber-job
jsonld:
- class_count: 0
  name: Jobber Context
  property_count: 7
  slug: jobber-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getjobber.com over HTTP.
  name: Jobber MCP Server
  slug: jobber
modified: '2026-05-25'
name: Jobber
nav: Providers
network: true
overview: 'Jobber publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Graph QL API. Tagged areas include Field Service Management, Home Service, Scheduling, Quoting, and Invoicing.


  The Jobber catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Jobber''s developer surface includes getting-started guide, authentication, developer portal, documentation, signup flow, developer console, pricing, and 46 more developer resources.'
plans:
- name: Jobber Plans Pricing
  plan_count: 13
  slug: jobber-plans-pricing
- name: Jobber Price Estimates
  plan_count: 0
  slug: jobber-price-estimates
random_paper: 28
rate_limits:
- limit_count: 2
  name: Jobber Rate Limits
  slug: jobber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Jobber — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: jobber-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Jobber API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: jobber-rules
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.6
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.0
    catalog_earned_first_party: 12.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 70.7
    developer_ergonomics: 66.7
    discoverability: 78.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jobber/jobber-2026-06-20T183746.png
security:
- kind: authentication
  name: Jobber Authentication
  slug: jobber-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jobber Domain Security
  slug: jobber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jobber Vulnerability Disclosure
  slug: jobber-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jobber
solutions:
- description: Residential and commercial cleaning operations.
  name: Cleaning
- description: Heating, ventilation, and air conditioning service.
  name: HVAC
- description: Residential and light-commercial plumbing.
  name: Plumbing
- description: Licensed electrical contractors.
  name: Electrical
- description: Recurring lawn maintenance, landscaping installs, and tree care.
  name: Landscaping and Lawn Care
- description: Interior and exterior residential painting.
  name: Painting
- description: Residential roofing and gutter service.
  name: Roofing
- description: General contractors, remodelers, and handyman businesses.
  name: Construction and Handyman
- description: Recurring chemical-treatment service businesses.
  name: Pest Control and Pool Care
tags:
- Field Service Management
- Home Service
- Scheduling
- Quoting
- Invoicing
- Dispatching
- Mobile Workforce
- CRM
- Software-as-a-Service
- GraphQL
- Canada
use_cases:
- description: Mirror Jobber clients into a marketing or CRM platform and push outreach events back into Jobber as Requests or Notes.
  name: CRM and Client Communications Sync
- description: Auto-create Jobs from accepted Quotes, schedule Visits, and post completion events to other systems.
  name: Quote and Job Workflow Automation
- description: Replicate Invoices, Payments, and Expenses into accounting (QuickBooks, Xero) or BI warehouses.
  name: Accounting and FinOps Integration
- description: Aggregate Visits, TimeSheetEntries, and Users to compute utilization, productivity, and route efficiency.
  name: Field Workforce Analytics
- description: Tie Requests and Leads back to ad and SEO sources to measure customer acquisition cost.
  name: Marketing Attribution
- description: Use Visit and User data to dispatch external crews from a third-party workforce management platform.
  name: Subcontractor and Crew Dispatching
- description: Wire inbound voice / chat AI assistants directly into Jobber Requests and scheduling mutations.
  name: AI Receptionist and Voice Booking
website: https://www.getjobber.com/
---
