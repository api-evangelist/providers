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
  - scopes
  - rate-limits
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: LeanData Agentic Access
  operation_count: 16
  slug: leandata-agentic-access
  summary_line: 16 operations · 12 acting
api_count: 3
apis:
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: <p>The availability endpoints return meeting configuration and open time slots used to render booking pages or refresh availability. Depending on the request context (routing, direct link, or reschedu
  name: LeanData 🗓️ Availability API
  phrasing_intents:
  - id: postV1SchedulingRouteAndFetchAvailability
    intent: Route and fetch availability for a booking
    question: How do I find the right host and their availability for a booking?
  - id: postV1SchedulingFetchAvailability
    intent: Refresh availability for a routing token
    question: Can I refresh availability for a routing token without rerouting?
  phrasing_ops: 2
  slug: leandata-availability-api
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: <p>This section outlines the endpoints used to retrieve scheduling data for building a custom calendaring experience. Both endpoints return the same structure of <strong>read-only</strong> information
  name: LeanData Legacy (still supported) API
  phrasing_intents:
  - id: postV1SchedulingRoute
    intent: Route a scheduling request to a person
    question: How do I route a scheduling request to the right person without fetching availability?
  - id: postV1SchedulingRetrieveInfo
    intent: Book a new meeting
    question: How do I book a new meeting through the legacy scheduling API?
  - id: postV1SchedulingRetrieveModificationInfo
    intent: Reschedule or cancel an existing meeting
    question: How do I reschedule or cancel an existing meeting?
  phrasing_ops: 3
  slug: leandata-legacy-still-supported-api
- baseURL: https://yourinstance.my.salesforce.com
  baseurl_source: declared
  description: The Matching API from LeanData — 1 operation(s) for matching.
  name: LeanData Matching API
  phrasing_intents:
  - id: postServicesApexrestLeanDataLeanDataAPI
    intent: Run one-time routing on records via a graph
    question: How do I run one-time routing in LeanData for existing Salesforce records that match a SOQL condition?
  phrasing_ops: 1
  slug: leandata-matching-api
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: '<p>Use these endpoints to finalize and book meetings after a timeslot has been selected.</p> <p>⚠️ <strong>Important:</strong> You <strong>must</strong> support both <code>POST /v1/meeting</code> and '
  name: LeanData 📆 Meetings > Create API
  phrasing_intents:
  - id: postV1Meeting
    intent: Book a meeting with a pre-assigned rep
    question: How do I book a meeting with a rep my routing logic already picked?
  - id: postV1RoundRobinMeeting
    intent: Book a meeting with a round-robin rep
    question: How do I book a meeting with the most appropriate available user from a round-robin pool?
  phrasing_ops: 2
  slug: leandata-meetings-create-api
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: The 📆 Meetings > Manage API from LeanData — 1 operation(s) for 📆 meetings > manage.
  name: LeanData 📆 Meetings > Manage API
  phrasing_intents:
  - id: patchV1Meeting:meetingId
    intent: Reschedule an existing meeting
    question: How do I move a booked meeting to a new start and end time?
  - id: deleteV1Meeting:meetingId
    intent: Cancel a scheduled meeting
    question: How do I cancel a meeting that was already scheduled?
  phrasing_ops: 2
  slug: leandata-meetings-manage-api
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: The 📆 Meetings > Retrieve API from LeanData — 2 operation(s) for 📆 meetings > retrieve.
  name: LeanData 📆 Meetings > Retrieve API
  slug: leandata-meetings-retrieve-api
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: '<p>This section describes the endpoints used to trigger 1x Routing for creating a custom orchestration experience, as well as to retrieve the status of the resulting job. When invoked, the 1x Routing '
  name: LeanData One Time Routing API
  phrasing_intents:
  - id: postOrchestrationV1OneTimeRouting
    intent: Trigger one-time routing
    question: How do I kick off one-time routing for a batch of records?
  - id: getOrchestrationV1OneTimeRouting:jobId
    intent: Check the status of a One-Time Routing job
    question: Has my One-Time Routing job finished running yet?
  phrasing_ops: 2
  slug: leandata-one-time-routing-api
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: <p>This section outlines the endpoints used to retrieve Routing Graphs information for building a custom orchestration experience. The endpoint returns information such as trigger node names, the edge
  name: LeanData Retrieve Routing Graphs Information API
  phrasing_intents:
  - id: getOrchestrationV1RoutingGraphs
    intent: List configured routing graphs
    question: Which routing graphs are configured for leads or contacts?
  phrasing_ops: 1
  slug: leandata-retrieve-routing-graphs-information-api
- baseURL: https://api.leandata.com
  baseurl_source: declared
  description: The 🧠 Scheduling Inputs API from LeanData — 1 operation(s) for 🧠 scheduling inputs.
  name: LeanData 🧠 Scheduling Inputs API
  phrasing_intents:
  - id: postV1SchedulingRetrieveInputs
    intent: Get fields required before availability lookup
    question: What fields does a scheduling link expect me to collect from a prospect?
  phrasing_ops: 1
  slug: leandata-scheduling-inputs-api
artifact_total: 37
collections:
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability 🗓️ Availability API
  slug: open-leandata-availability-api
- collection_type: open
  name: LeanData BookIt API
  slug: open-leandata-bookit
- collection_type: open
  name: LeanData Graph API
  slug: open-leandata-graph
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability Legacy (still supported) API
  slug: open-leandata-legacy-still-supported-api
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability Matching API
  slug: open-leandata-matching-api
- collection_type: open
  name: LeanData Matching and Round Robin API
  slug: open-leandata-matching
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability 📆 Meetings > Create API
  slug: open-leandata-meetings-create-api
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability 📆 Meetings > Manage API
  slug: open-leandata-meetings-manage-api
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability 📆 Meetings > Retrieve API
  slug: open-leandata-meetings-retrieve-api
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability One Time Routing API
  slug: open-leandata-one-time-routing-api
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability Retrieve Routing Graphs Information API
  slug: open-leandata-retrieve-routing-graphs-information-api
- collection_type: open
  name: LeanData BookIt 🗓️ Availability 🗓️ Availability 🧠 Scheduling Inputs API
  slug: open-leandata-scheduling-inputs-api
common:
- group: auth
  href: https://artifacts.apis.io/leandata/security/leandata-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leandata-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/leandata/agentic-access/leandata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leandata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/leandata/security/leandata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leandata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leandata.com
- group: start
  title: LeanData API Documentation
  type: Portal
  url: https://docs.leandata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leandata.com
- group: docs
  title: Legacy Matching API Documentation
  type: Documentation
  url: https://api.leandatainc.com
- group: start
  title: LeanData Help Center
  type: SupportPortal
  url: https://leandatahelp.zendesk.com
- group: start
  title: LeanData Support
  type: SupportPortal
  url: https://support.leandata.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://leandatahelp.zendesk.com/hc/en-us/sections/360002566353-Release-Notes
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leandata.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/leandata/plans/leandata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leandata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leandata/rate-limits/leandata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leandata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leandata/finops/leandata-finops.yml
  title: ''
  type: FinOps
  url: finops/leandata-finops.yml
- group: other
  title: LeanData Platform
  type: Product
  url: https://www.leandata.com/platform/
- group: other
  title: Orchestration
  type: Product
  url: https://www.leandata.com/platform/orchestration/
- group: other
  title: BookIt
  type: Product
  url: https://www.leandata.com/platform/bookit/
- group: other
  title: Buying Groups
  type: Product
  url: https://www.leandata.com/platform/buying-groups/
- group: build
  title: ''
  type: Integrations
  url: https://www.leandata.com/platform/integrations/
- group: other
  title: ''
  type: Customers
  url: https://www.leandata.com/customers/
- group: learn
  title: Learning Center
  type: Training
  url: https://www.leandata.com/learning-center/
- group: learn
  title: LeanData Certification
  type: Training
  url: https://www.leandata.com/certification/
- group: other
  title: ''
  type: Resources
  url: https://www.leandata.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.leandata.com/blog/
- group: operate
  title: OpsStars Community
  type: Forums
  url: https://www.opsstars.com/
- group: other
  title: LeanData on Salesforce AppExchange
  type: AppExchange
  url: https://appexchange.salesforce.com/listingDetail?listingId=a0N3000000B4HCREA3
- group: other
  title: ''
  type: Company
  url: https://www.leandata.com/company/
- group: company
  title: ''
  type: Careers
  url: https://www.leandata.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.leandata.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://www.leandata.com/press/
- group: auth
  title: LeanData Trust Center (SafeBase)
  type: TrustCenter
  url: https://trust.leandata.com/
- group: auth
  href: https://artifacts.apis.io/leandata/security/leandata-trust-center.yml
  title: Trust center profile
  type: TrustCenter
  url: security/leandata-trust-center.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leandata.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leandata.com/terms-of-service/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leandatainc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/leandatainc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@leandatainc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leandata
- group: auth
  href: https://artifacts.apis.io/leandata/authentication/leandata-authentication.yml
  title: X-Api-Key (BookIt, Graph); Salesforce OAuth 2.0 Connected App (Matching, Round Robin); OAuth 2.1 (BookIt MCP)
  type: Authentication
  url: authentication/leandata-authentication.yml
- group: start
  title: LeanData API Documentation
  type: DeveloperPortal
  url: https://docs.leandata.com
- group: docs
  title: LeanData API reference (Postman documenter)
  type: APIReference
  url: https://docs.leandata.com
- group: start
  title: Get Started with the LeanData APIs
  type: GettingStarted
  url: https://docs.leandata.com
- group: build
  title: LeanData's Public Workspace
  type: Postman
  url: https://www.postman.com/leandata/workspace/leandata-s-public-workspace
- group: operate
  title: LeanData Support
  type: Support
  url: https://support.leandata.com
- group: start
  title: LeanData application login
  type: Login
  url: https://login.leandata.com
- group: start
  title: Request a demo (no self-service signup)
  type: SignUp
  url: https://www.leandata.com/demo-request/
- group: agent
  href: https://artifacts.apis.io/leandata/mcp/leandata-mcp.yml
  title: LeanData BookIt MCP (remote, https://mcp.leandata.com/mcp)
  type: MCPServer
  url: mcp/leandata-mcp.yml
- group: build
  href: https://artifacts.apis.io/leandata/mcp/leandata-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/leandata-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/leandata/well-known/leandata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leandata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/leandata/llms/leandata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leandata-llms.txt
- group: auth
  href: https://artifacts.apis.io/leandata/scopes/leandata-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leandata-scopes.yml
- group: design
  href: https://artifacts.apis.io/leandata/conventions/leandata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leandata-conventions.yml
- group: design
  href: https://artifacts.apis.io/leandata/errors/leandata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leandata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leandata/data-model/leandata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leandata-data-model.yml
- group: design
  href: https://artifacts.apis.io/leandata/lifecycle/leandata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leandata-lifecycle.yml
- group: operate
  title: LeanData Status
  type: StatusPage
  url: https://status.leandata.com
- group: operate
  href: https://artifacts.apis.io/leandata/changelog/leandata-changelog.yml
  title: LeanData release history
  type: ChangeLog
  url: changelog/leandata-changelog.yml
- group: design
  href: https://artifacts.apis.io/leandata/conformance/leandata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leandata-conformance.yml
- group: auth
  title: SOC 2 Type 2, GDPR, CCPA
  type: Compliance
  url: https://trust.leandata.com/
- group: auth
  href: https://artifacts.apis.io/leandata/security/leandata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leandata-vulnerability-disclosure.yml
- group: auth
  title: Responsible Disclosure
  type: Security
  url: https://trust.leandata.com/?itemUid=64c9680b-ef79-4c92-baa0-13b541954bef
- group: build
  href: https://artifacts.apis.io/leandata/packages/leandata-packages.yml
  title: ''
  type: Packages
  url: packages/leandata-packages.yml
- group: design
  href: https://artifacts.apis.io/leandata/components/leandata-components.yml
  title: ''
  type: Components
  url: components/leandata-components.yml
- group: agent
  href: https://artifacts.apis.io/leandata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/leandata/overlays/leandata-availability-overlay.yaml
  title: API Evangelist overlays
  type: Overlay
  url: overlays/leandata-availability-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/leandata/terms/leandata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leandata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leandata/privacy/leandata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leandata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leandata/eligibility/leandata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leandata-eligibility.yml
created: '2026-05-25'
description: LeanData is a Sunnyvale, California revenue orchestration platform built on the Salesforce ecosystem. The company is best known for inventing lead-to- account matching and lead routing for B2B revenue teams; its managed package on the Salesforce AppExchange has been deployed by more than 1,000 B2B companies including Uber, Palo Alto Networks, Shopify, Zoom, New Relic, Snowflake, and DocuSign. The current platform spans four product lines — Orchestration (lead/contact/account routing, deduplication, SLAs, signal workflows), BookIt (forms, handoff, and links-based scheduling), Buying Groups (multi-stakeholder pipeline and engagement), and Revenue Insights (reporting and analytics). LeanData exposes four developer APIs that wrap the platform's core capabilities — the Matching API (real-time lead / contact / account identification from external systems), the Round Robin API (advanced weighted distribution, working hours, and vacation-aware assignment), the BookIt API (scheduling
  inputs, availability, and meeting CRUD for custom UIs), and the Graph API (one-time routing and routing-graph metadata for custom orchestration). The Matching and Round Robin APIs are Salesforce-native and dispatched through the managed package's Apex REST endpoint at /services/apexrest/LeanData/LeanDataAPI, authenticated with the customer's own Salesforce OAuth 2.0 Connected App; BookIt and Graph are hosted at api.leandata.com behind AWS API Gateway and authenticated with a server-side API key in an X-Api-Key header. Since the Q2 2026 release LeanData also runs a hosted BookIt MCP server at https://mcp.leandata.com/mcp — currently labelled beta — which exposes BookIt scheduling and operational data to MCP-compatible AI clients under OAuth 2.1 with PKCE and dynamic client registration, with admin, user and partner scopes and tool visibility filtered by the caller's BookIt permission set. Developer documentation is published as a public Postman collection at docs.leandata.com. Commercial
  offerings are tiered across Standard, Advanced, Premium, and Enterprise editions of Orchestration plus BookIt scheduling products and Buying Groups, with implementation services billed separately.
finops:
- has_sources: true
  method: derived
  name: LeanData Finops
  primary_unit: ''
  service_category: ''
  slug: leandata-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leandata.png
layout: provider
mcp_servers:
- description: LeanData ships a hosted, remote BookIt MCP server, announced in the Q2 2026 release. It exposes BookIt scheduling and operational data to any MCP client (Claude, ChatGPT, Agentforce, Cursor) and is au
  name: LeanData BookIt MCP (remote, https://mcp.leandata.com/mcp)
  slug: leandata-bookit-mcp
modified: '2026-08-13'
name: LeanData
nav: Providers
network: true
overview: 'LeanData publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including 🗓️ Availability API, Legacy (still supported) API, Matching API, and 6 more. Tagged areas include Revenue Operations, Lead Routing, Lead to Account Matching, Salesforce, and Sales Engagement.


  The LeanData catalog on APIs.io includes 1 Spectral governance ruleset.


  LeanData''s developer surface includes developer portal, documentation, changelog, pricing, training material, engineering blog, YouTube channel, and 61 more developer resources.'
plans:
- name: LeanData Plans Pricing
  plan_count: 8
  slug: leandata-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: LeanData Rate Limits
  slug: leandata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: LeanData API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: leandata-rules
scopes:
- name: LeanData Scopes
  scope_count: 4
  slug: leandata-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.82
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 46.1
    developer_ergonomics: 59.9
    discoverability: 81.7
    operational_transparency: 47.6
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 88.9
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leandata/leandata-2026-06-20T184358.png
security:
- kind: authentication
  name: LeanData Authentication
  slug: leandata-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: LeanData Domain Security
  slug: leandata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LeanData Vulnerability Disclosure
  slug: leandata-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: LeanData Trust Center
  slug: leandata-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA
skill_count: 5
skills:
- name: Book a meeting with LeanData BookIt
  slug: leandata-book-a-meeting
  url: https://artifacts.apis.io/leandata/skills/leandata-book-a-meeting.md
- name: Connect an AI client to the LeanData BookIt MCP server
  slug: leandata-connect-bookit-mcp
  url: https://artifacts.apis.io/leandata/skills/leandata-connect-bookit-mcp.md
- name: Retrieve, reschedule and cancel a LeanData BookIt meeting
  slug: leandata-manage-a-meeting
  url: https://artifacts.apis.io/leandata/skills/leandata-manage-a-meeting.md
- name: Match a lead, contact or account with the LeanData Matching API
  slug: leandata-match-lead-to-account
  url: https://artifacts.apis.io/leandata/skills/leandata-match-lead-to-account.md
- name: Run LeanData one-time routing against a Salesforce object set
  slug: leandata-run-one-time-routing
  url: https://artifacts.apis.io/leandata/skills/leandata-run-one-time-routing.md
slug: leandata
tags:
- Revenue Operations
- Lead Routing
- Lead to Account Matching
- Salesforce
- Sales Engagement
- Sales Productivity
- Marketing Operations
- Scheduling
- Meeting Booking
- Account Based Marketing
- Buying Groups
- Signal-Orchestration
- Go-To-Market
- CRM
- App Exchange
website: https://www.leandata.com
---
