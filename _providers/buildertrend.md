---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Buildertrend Agentic Access
  operation_count: 11
  slug: buildertrend-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- baseURL: https://developer.buildertrend.com/api
  baseurl_source: declared
  description: Exchange your app's consumer key and secret for an access token. For a user sign-in token (PKCE), which comes from Buildertrend's sign-in service rather than this API, see the introduction above.
  name: Buildertrend Authentication API
  slug: buildertrend-authentication-api
- baseURL: https://developer.buildertrend.com/api
  baseurl_source: declared
  description: List and read the jobs the linked user can see, create jobs from the linked user's templates, and read the people on those jobs.
  name: Buildertrend Jobs API
  slug: buildertrend-jobs-api
- baseURL: https://developer.buildertrend.com/api
  baseurl_source: declared
  description: Tasks on the jobs the linked user can see.
  name: Buildertrend Tasks API
  slug: buildertrend-tasks-api
- baseURL: https://developer.buildertrend.com/api
  baseurl_source: declared
  description: Checks that need no token.
  name: Buildertrend Utility API
  slug: buildertrend-utility-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/buildertrend/capabilities/buildertrend-capability-edges.yml
  title: Buildertrend Business Capability Map
  type: CapabilityMap
  url: capabilities/buildertrend-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/buildertrend/agentic-access/buildertrend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buildertrend-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/buildertrend/rate-limits/buildertrend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buildertrend-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/buildertrend/rules/buildertrend-rules.yml
  title: ''
  type: Spectral
  url: rules/buildertrend-rules.yml
- group: design
  href: https://artifacts.apis.io/buildertrend/json-ld/buildertrend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/buildertrend-context.jsonld
- group: design
  href: https://artifacts.apis.io/buildertrend/vocabulary/buildertrend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/buildertrend-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/buildertrend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/buildertrend/data-model/buildertrend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buildertrend-data-model.yml
- group: design
  href: https://artifacts.apis.io/buildertrend/conventions/buildertrend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buildertrend-conventions.yml
- group: operate
  href: https://artifacts.apis.io/buildertrend/lifecycle/buildertrend-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/buildertrend-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/buildertrend/lifecycle/buildertrend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buildertrend-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/buildertrend/errors/buildertrend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buildertrend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buildertrend/conformance/buildertrend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buildertrend-conformance.yml
- group: other
  href: https://artifacts.apis.io/buildertrend/overlays/buildertrend-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/buildertrend-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/buildertrend/hosts/buildertrend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildertrend-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildertrend/vendors/buildertrend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildertrend-vendors.yml
- group: auth
  href: https://artifacts.apis.io/buildertrend/scopes/buildertrend-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/buildertrend-scopes.yml
- group: auth
  href: https://artifacts.apis.io/buildertrend/authentication/buildertrend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buildertrend-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.buildertrend.com/
- group: auth
  href: https://artifacts.apis.io/buildertrend/security/buildertrend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildertrend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildertrend.com/
- group: other
  title: ''
  type: Features
  url: https://buildertrend.com/product-overview/
- group: commercial
  title: ''
  type: Pricing
  url: https://buildertrend.com/pricing/
- group: build
  title: ''
  type: IntegrationsMarketplace
  url: https://buildertrend.com/marketplace/
- group: operate
  title: ''
  type: Support
  url: https://buildertrend.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://buildertrend.com/help-articles/
- group: learn
  title: ''
  type: LearningAcademy
  url: https://buildertrend.com/buildertrend-learning-academy/
- group: other
  title: ''
  type: ProductUpdates
  url: https://buildertrend.com/product-updates/
- group: company
  title: ''
  type: Blog
  url: https://buildertrend.com/blog/
- group: company
  title: ''
  type: AboutUs
  url: https://buildertrend.com/about/
- group: company
  title: ''
  type: Careers
  url: https://buildertrend.com/careers/
- group: operate
  title: ''
  type: ContactUs
  url: https://buildertrend.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://buildertrend.net/app/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buildertrend.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buildertrend.com/privacy-notice/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildertrend
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/buildertrend/id504370616
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.BuilderTREND.btMobileApp
- group: company
  title: ''
  type: Twitter
  url: https://x.com/buildertrend
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/buildertrend/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/buildertrend/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/buildertrend/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Buildertrend
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/buildertrend/product-toolkit
created: '2026-05-25'
description: Buildertrend is an Omaha, Nebraska-based cloud construction-management platform serving residential home builders, remodelers, and specialty trade contractors. The product consolidates sales (CRM, leads, proposals, contracts, email marketing), project management (schedule, daily logs, selections, change orders, warranties, sub portal, client portal), and financial management (estimates, bids, takeoff, job-costing budgets, bills, purchase orders, invoices, online payments) into a single web and mobile application that the company says is trusted by 20,000+ builders. Pricing is presented on its pricing page with sales-led onboarding, and the platform connects to accounting and trade tools through an integrations marketplace. Buildertrend runs a developer portal at developer.buildertrend.com for its early pre-release Open API (waitlist access), with a published OpenAPI 3.0.3 reference; the hostnames api.buildertrend.com, app.buildertrend.com and support.buildertrend.com do not
  resolve in DNS (checked 2026-11-11), and the web application is served from buildertrend.net. The public surface documented here is limited to marketing, help articles, integrations marketplace, mobile apps, and corporate resources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buildertrend.png
json_schemas:
- name: JobCreateRequest
  property_count: 4
  slug: buildertrend-job-create-request
- name: JobDetails
  property_count: 12
  slug: buildertrend-job-details
- name: TaskCreateRequest
  property_count: 10
  slug: buildertrend-task-create-request
- name: Task
  property_count: 14
  slug: buildertrend-task
- name: TaskUpdateRequest
  property_count: 5
  slug: buildertrend-task-update-request
- name: TokenResponse
  property_count: 3
  slug: buildertrend-token-response
jsonld:
- class_count: 21
  name: Buildertrend Context
  property_count: 45
  slug: buildertrend-context
layout: provider
modified: '2026-11-11'
name: Buildertrend
nav: Providers
network: true
overview: 'Buildertrend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Jobs API, Tasks API, and 1 more. Tagged areas include Construction, Construction Management, Residential Construction, Home Builders, and Remodeling.


  The Buildertrend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Buildertrend''s developer surface includes authentication, pricing, support, engineering blog, YouTube channel, and 39 more developer resources.'
plans:
- name: Buildertrend Plans Pricing
  plan_count: 0
  slug: buildertrend-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Buildertrend Rate Limits
  slug: buildertrend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Buildertrend API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 6
  slug: buildertrend-rules
scopes:
- name: Buildertrend Scopes
  scope_count: 4
  slug: buildertrend-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.59
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 67.1
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buildertrend/buildertrend-2026-06-20T173819.png
security:
- kind: authentication
  name: Buildertrend Authentication
  slug: buildertrend-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Buildertrend Domain Security
  slug: buildertrend-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: buildertrend-create-job-from-template
  slug: buildertrend-create-job-from-template
  url: https://artifacts.apis.io/buildertrend/skills/buildertrend-create-job-from-template.md
- name: buildertrend-manage-job-tasks
  slug: buildertrend-manage-job-tasks
  url: https://artifacts.apis.io/buildertrend/skills/buildertrend-manage-job-tasks.md
slug: buildertrend
tags:
- Construction
- Construction Management
- Residential Construction
- Home Builders
- Remodeling
- Specialty Contractors
- Project Management
- Job Costing
- Estimating
- Scheduling
- CRM
- Proposals
- Change Orders
- Purchase Orders
- Invoicing
- Client Portal
- Subcontractor Portal
- Mobile App
- Software-as-a-Service
- Vertical SaaS
- Construction Technology
website: https://buildertrend.com/
---
