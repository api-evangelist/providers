---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: Scheduled times at which an assigned technician performs work for a job.
  name: Dispatch Appointments API
  slug: dispatch-appointments-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: OAuth 2.0 token issuance and refresh.
  name: Dispatch Authentication API
  slug: dispatch-authentication-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: Brands or divisions controlling logo and copy. Accessible only to job sources.
  name: Dispatch Brands API
  slug: dispatch-brands-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: The homeowner or end customer a job belongs to.
  name: Dispatch Customers API
  slug: dispatch-customers-api
- baseURL: https://files-api.dispatch.me
  baseurl_source: contract
  description: Files and photos associated with a job.
  name: Dispatch Files API
  slug: dispatch-files-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: A single body of work for a customer, assigned to an organization.
  name: Dispatch Jobs API
  slug: dispatch-jobs-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: The branch or third-party service provider responsible for doing the work.
  name: Dispatch Organizations API
  slug: dispatch-organizations-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: Where job information originated.
  name: Dispatch Sources API
  slug: dispatch-sources-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: Customer surveys sent when an appointment or job completes.
  name: Dispatch Survey Responses API
  slug: dispatch-survey-responses-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: Dispatchers and technicians using the Dispatch applications.
  name: Dispatch Users API
  slug: dispatch-users-api
- baseURL: https://api.dispatch.me
  baseurl_source: declared
  description: Composite object creating jobs, customers, organizations and appointments in one call.
  name: Dispatch Work Orders API
  slug: dispatch-work-orders-api
artifact_total: 29
asyncapis:
- description: ''
  name: Dispatch Webhooks
  slug: dispatch-webhooks
collections:
- collection_type: open
  name: Dispatch Files API v1 Appointments API
  slug: open-dispatch-appointments-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Authentication API
  slug: open-dispatch-authentication-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Brands API
  slug: open-dispatch-brands-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Customers API
  slug: open-dispatch-customers-api
- collection_type: open
  name: Dispatch API v1 Appointments Files API
  slug: open-dispatch-files-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Jobs API
  slug: open-dispatch-jobs-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Organizations API
  slug: open-dispatch-organizations-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Sources API
  slug: open-dispatch-sources-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Survey Responses API
  slug: open-dispatch-survey-responses-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Users API
  slug: open-dispatch-users-api
- collection_type: open
  name: Dispatch Files API v1 Appointments Work Orders API
  slug: open-dispatch-work-orders-api
common:
- group: company
  title: ''
  type: Blog
  url: https://dispatch.me/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://dispatch.me/feed/
- group: other
  href: https://artifacts.apis.io/dispatch/overlays/dispatch-files-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dispatch-files-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://dispatch.me
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/DispatchMe/v3-api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/DispatchMe/v3-api-docs/blob/master/source/index.html.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/DispatchMe/v3-api-docs/blob/master/source/index.html.md#getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DispatchMe
- group: company
  title: ''
  type: Blog
  url: https://dispatch.me/blog
- group: operate
  title: ''
  type: Support
  url: https://dispatch.me/contact
- group: start
  title: ''
  type: Login
  url: https://dispatch.me/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dispatch.me/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dispatch.me/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dispatch.me
- group: auth
  href: https://artifacts.apis.io/dispatch/authentication/dispatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dispatch-authentication.yml
- group: design
  href: https://artifacts.apis.io/dispatch/conventions/dispatch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dispatch-conventions.yml
- group: design
  href: https://artifacts.apis.io/dispatch/errors/dispatch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dispatch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dispatch/lifecycle/dispatch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dispatch-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/dispatch/sandbox/dispatch-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dispatch-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dispatch/data-model/dispatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dispatch-data-model.yml
- group: design
  href: https://artifacts.apis.io/dispatch/conformance/dispatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dispatch-conformance.yml
- group: design
  href: https://artifacts.apis.io/dispatch/asyncapi/dispatch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dispatch-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dispatch/well-known/dispatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dispatch-well-known.yml
- group: build
  href: https://artifacts.apis.io/dispatch/packages/dispatch-packages.yml
  title: ''
  type: Packages
  url: packages/dispatch-packages.yml
- group: build
  href: https://artifacts.apis.io/dispatch/packages/dispatch-packages.yml
  title: ''
  type: SDKs
  url: packages/dispatch-packages.yml
- group: agent
  href: https://artifacts.apis.io/dispatch/mcp/dispatch-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dispatch-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dispatch/llms/dispatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dispatch-llms.txt
- group: agent
  href: https://artifacts.apis.io/dispatch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/dispatch/security/dispatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dispatch-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dispatch/terms/dispatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dispatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dispatch/privacy/dispatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dispatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dispatch/eligibility/dispatch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dispatch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dispatch/ai-preferences/dispatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dispatch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dispatch/data-license/dispatch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dispatch-data-license.yml
created: '2026-07-17'
description: Dispatch (Dispatch Technologies, Boston MA) is a service-orchestration platform for enterprises that fulfil work through networks of independent contractors and third-party service providers - manufacturer warranty, home and property claims, retail, franchise and proptech. Dispatch gives the brand visibility into work performed by providers who keep using their own field-service tools, and gives the homeowner a tracked, branded service experience. Its public REST API v3 exposes the core business objects - jobs, customers, organizations, appointments, users, sources, brands, survey responses and composite work orders - to job sources such as warranty companies and equipment manufacturers, and to service enterprises running first-party branch networks. The API is secured with OAuth 2.0 bearer tokens, offers a full sandbox environment, and is documented in a public GitHub repository.
image: https://dispatch.me/wp-content/uploads/2019/11/cropped-favicon-1-300x300.png
layout: provider
modified: '2026-10-06'
name: Dispatch
nav: Providers
network: true
overview: 'Dispatch publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Appointments API, Authentication API, Brands API, and 8 more. Tagged areas include Field Service Management, Service Orchestration, Work Orders, Scheduling, and Contractor Networks.


  The Dispatch catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dispatch''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 27 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Dispatch API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 5
  slug: dispatch-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.16
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 24.0
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dispatch/dispatch-2026-07-25T212107.png
security:
- kind: authentication
  name: Dispatch Authentication
  slug: dispatch-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Dispatch Domain Security
  slug: dispatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Dispatch a work order
  slug: dispatch-dispatch-a-work-order
  url: https://artifacts.apis.io/dispatch/skills/dispatch-dispatch-a-work-order.md
- name: Schedule and track an appointment
  slug: dispatch-schedule-and-track-an-appointment
  url: https://artifacts.apis.io/dispatch/skills/dispatch-schedule-and-track-an-appointment.md
- name: Sync customers and organizations with external IDs
  slug: dispatch-sync-customers-and-organizations
  url: https://artifacts.apis.io/dispatch/skills/dispatch-sync-customers-and-organizations.md
slug: dispatch
tags:
- Field Service Management
- Service Orchestration
- Work Orders
- Scheduling
- Contractor Networks
- Home Services
- Warranty
- Customer Experience
- Logistics
- Company
website: https://dispatch.me
---
