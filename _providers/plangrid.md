---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PlanGrid Agentic Access
  operation_count: 8
  slug: plangrid-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 2
apis:
- baseURL: https://io.plangrid.com
  baseurl_source: declared
  description: The Batch API from PlanGrid — 1 operation(s) for batch.
  name: PlanGrid Batch API
  phrasing_intents:
  - id: send-batch-request
    intent: Send a batch of requests
    question: How do I send several PlanGrid requests in one batch?
  phrasing_ops: 1
  slug: plangrid-batch-api
- baseURL: https://io.plangrid.com
  baseurl_source: declared
  description: The Me API from PlanGrid — 1 operation(s) for me.
  name: PlanGrid Me API
  phrasing_intents:
  - id: get-user-profile
    intent: Get my user profile
    question: Which user profile does my API key belong to?
  phrasing_ops: 1
  slug: plangrid-me-api
- baseURL: https://io.plangrid.com
  baseurl_source: declared
  description: The Oauth API from PlanGrid — 2 operation(s) for oauth.
  name: PlanGrid OAuth API
  phrasing_intents:
  - id: retrieve-authorization-code
    intent: Start OAuth authorization
    question: How do I get an authorization code for my app?
  - id: retrieve-access-token
    intent: Exchange an authorization code for a token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: plangrid-oauth-api
- baseURL: https://io.plangrid.com
  baseurl_source: declared
  description: The Projects API from PlanGrid — 2 operation(s) for projects.
  name: PlanGrid Projects API
  phrasing_intents:
  - id: create-project
    intent: Create a new construction project
    question: How do I create a new PlanGrid project for a job site?
  - id: list-all-projects
    intent: List projects I'm a member of
    question: Which construction projects is my PlanGrid account a member of?
  - id: get-rfi-return-message-in-a-project
    intent: Get the return message on an RFI
    question: What did the subcontractor reply on a specific RFI?
  phrasing_ops: 3
  slug: plangrid-projects-api
- baseURL: https://io.plangrid.com
  baseurl_source: declared
  description: The Rate Limits API from PlanGrid — 1 operation(s) for rate limits.
  name: PlanGrid Rate Limits API
  phrasing_intents:
  - id: retrieve-rate-limits
    intent: List the API rate limits on my key
    question: Which API endpoints am I currently rate-limited on?
  phrasing_ops: 1
  slug: plangrid-rate-limits-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/plangrid/plans/plangrid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plangrid-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/plangrid/agentic-access/plangrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plangrid-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/plangrid/rules/plangrid-rules.yml
  title: ''
  type: Spectral
  url: rules/plangrid-rules.yml
- group: other
  href: https://artifacts.apis.io/plangrid/hosts/plangrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plangrid-hosts.yml
- group: other
  href: https://artifacts.apis.io/plangrid/vendors/plangrid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plangrid-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.autodesk.com/trust/overview
- group: commercial
  href: https://www.autodesk.com/company/legal-notices-trademarks/privacy-statement
  title: ''
  type: PrivacyPolicy
  url: https://www.autodesk.com/company/legal-notices-trademarks/privacy-statement?_ga=2.254122760.1430555354.1713426746-2055187556.1708148316
- group: commercial
  title: ''
  type: Pricing
  url: https://construction.autodesk.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: http://www.autodesk.com/company/newsroom/overview
- group: company
  title: ''
  type: Blog
  url: https://blogs.autodesk.com/blog/test/
- group: company
  title: ''
  type: Website
  url: https://construction.autodesk.com/products/plangrid/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.plangrid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.plangrid.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.plangrid.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.plangrid.com/reference/getting-started-1
- group: operate
  title: ''
  type: Support
  url: https://help.plangrid.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plangrid
- group: auth
  href: https://artifacts.apis.io/plangrid/authentication/plangrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plangrid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plangrid/scopes/plangrid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plangrid-scopes.yml
- group: build
  href: https://artifacts.apis.io/plangrid/packages/plangrid-packages.yml
  title: ''
  type: SDKs
  url: packages/plangrid-packages.yml
- group: build
  href: https://artifacts.apis.io/plangrid/packages/plangrid-packages.yml
  title: ''
  type: Packages
  url: packages/plangrid-packages.yml
- group: agent
  href: https://artifacts.apis.io/plangrid/mcp/plangrid-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/plangrid-mcp.yml
- group: design
  href: https://artifacts.apis.io/plangrid/conformance/plangrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plangrid-conformance.yml
- group: design
  href: https://artifacts.apis.io/plangrid/errors/plangrid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plangrid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plangrid/lifecycle/plangrid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plangrid-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.plangrid.com/reference/api-versioning
- group: operate
  href: https://artifacts.apis.io/plangrid/changelog/plangrid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plangrid-changelog.yml
- group: design
  href: https://artifacts.apis.io/plangrid/conventions/plangrid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plangrid-conventions.yml
- group: design
  href: https://artifacts.apis.io/plangrid/data-model/plangrid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plangrid-data-model.yml
- group: auth
  href: https://artifacts.apis.io/plangrid/security/plangrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plangrid-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/plangrid/deprecation/plangrid-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/plangrid-deprecation-policy.yml
created: '2026-07-17'
description: PlanGrid is a construction productivity platform (now part of Autodesk Construction Cloud) that gives field and office teams access to construction drawings, sheets, documents, photos, RFIs, submittals, field reports, tasks, and punch lists on web and mobile. The PlanGrid API is a REST API served from io.plangrid.com that lets developers programmatically manage projects, annotations, comments, documents, photos, sheets and versions, snapshots, RFIs, submittal packages, field reports, tasks and task lists, roles, and project team users. It supports OAuth 2.0 (authorization code and implicit grants) as well as HTTP Basic API-key authentication, media-type versioning via the Accept header, cursor-based pagination, batch requests, and multi-step file upload workflows for PDFs, photos, and documents.
finops:
- has_sources: true
  method: derived
  name: PlanGrid Finops
  primary_unit: ''
  service_category: ''
  slug: plangrid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plangrid.png
layout: provider
modified: '2026-07-20'
name: PlanGrid
nav: Providers
network: true
overview: 'PlanGrid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Batch API, Me API, OAuth API, and 2 more. Tagged areas include Company, Enterprise, Construction, Construction Technology, and Project Management.


  The PlanGrid catalog on APIs.io includes 1 Spectral governance ruleset.


  PlanGrid''s developer surface includes pricing, engineering blog, documentation, API reference, getting-started guide, support, authentication, and 24 more developer resources.'
plans:
- name: PlanGrid Plans Pricing
  plan_count: 3
  slug: plangrid-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: PlanGrid API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 1
  slug: plangrid-rules
scopes:
- name: PlanGrid Scopes
  scope_count: 2
  slug: plangrid-scopes
  summary_line: 2 scopes · authorizationCode/implicit
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.38
  coverage:
    artifact_dirs: 33
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 58.4
    developer_ergonomics: 50.0
    discoverability: 67.9
    operational_transparency: 31.0
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plangrid/plangrid-2026-09-02T151414.png
security:
- kind: authentication
  name: PlanGrid Authentication
  slug: plangrid-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: PlanGrid Domain Security
  slug: plangrid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: plangrid
tags:
- Company
- Enterprise
- Construction
- Construction Technology
- Project Management
- Field Reports
- Documents
- RFIs
- REST API
- Autodesk
website: https://construction.autodesk.com/products/plangrid/
---
