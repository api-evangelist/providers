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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Badger Maps Agentic Access
  operation_count: 13
  slug: badger-maps-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://badgerapis.badgermapping.com/api/2
  baseurl_source: declared
  description: Accounts (customers) - the businesses and contacts a rep maps and visits.
  name: Badger Maps Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts (customers)
    question: Which customers are in my account?
  - id: createAccount
    intent: Create an account (customer)
    question: How do I add a new customer to my account?
  - id: getAccount
    intent: Get an account and its locations
    question: What locations and custom fields does a customer have?
  - id: updateAccount
    intent: Update an account
    question: Can I change the owner of an existing customer account?
  - id: deleteAccount
    intent: Delete an account
    question: How do I remove a customer from my account?
  phrasing_ops: 5
  slug: badger-maps-accounts-api
- baseURL: https://badgerapis.badgermapping.com/api/2
  baseurl_source: declared
  description: Timestamped activity logs recorded against an account (the /appointments/ resource).
  name: Badger Maps Check-Ins API
  phrasing_intents:
  - id: listCheckIns
    intent: List check-ins for an account
    question: Which check-ins have been recorded against a customer?
  - id: createCheckIn
    intent: Record a check-in for an account
    question: How do I record a visit to a customer's site?
  phrasing_ops: 2
  slug: badger-maps-check-ins-api
- baseURL: https://badgerapis.badgermapping.com/api/2
  baseurl_source: declared
  description: Physical, geocoded locations attached to an account.
  name: Badger Maps Locations API
  phrasing_intents:
  - id: updateLocation
    intent: Update an account location
    question: How do I change the address of a location on my account?
  phrasing_ops: 1
  slug: badger-maps-locations-api
- baseURL: https://badgerapis.badgermapping.com/api/2
  baseurl_source: declared
  description: Optimized driving routes and their ordered waypoints.
  name: Badger Maps Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List my routes
    question: Which routes have I planned for today?
  - id: getRoute
    intent: Get a route with its waypoints
    question: What stops are on a specific route and in what order?
  phrasing_ops: 2
  slug: badger-maps-routes-api
- baseURL: https://badgerapis.badgermapping.com/api/2
  baseurl_source: declared
  description: Authentication, the authenticated user profile, and user search.
  name: Badger Maps Users API
  phrasing_intents:
  - id: login
    intent: Get an API token
    question: How do I get an API token to call the Badger Maps API?
  - id: getProfile
    intent: Get the authenticated user's profile
    question: What company and profile settings does the logged-in user have?
  - id: searchUsers
    intent: Search managed users
    question: How do I find a user by email or user ID?
  phrasing_ops: 3
  slug: badger-maps-users-api
artifact_total: 24
asyncapis:
- description: ''
  name: Badger Maps Webhooks
  slug: badger-maps-webhooks
collections:
- collection_type: open
  name: Badger Maps Accounts API
  slug: open-badger-maps-accounts-api
- collection_type: open
  name: Badger Maps Accounts Check-Ins API
  slug: open-badger-maps-check-ins-api
- collection_type: open
  name: Badger Maps Accounts Locations API
  slug: open-badger-maps-locations-api
- collection_type: open
  name: Badger Maps Accounts Routes API
  slug: open-badger-maps-routes-api
- collection_type: open
  name: Badger Maps Accounts Users API
  slug: open-badger-maps-users-api
- collection_type: open
  name: Badger Maps API
  slug: open-badger-maps
common:
- group: other
  href: https://artifacts.apis.io/badger-maps/capabilities/badger-maps-capability-edges.yml
  title: Badger Maps Business Capability Map
  type: CapabilityMap
  url: capabilities/badger-maps-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/badger-maps/agentic-access/badger-maps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/badger-maps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/badger-maps/security/badger-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/badger-maps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/badger-maps/authentication/badger-maps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/badger-maps-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BadgerMaps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/badger-maps
- group: company
  title: ''
  type: Website
  url: https://www.badgermapping.com
- group: docs
  title: ''
  type: Documentation
  url: https://badgerupdatedapi.docs.apiary.io/
- group: commercial
  href: https://artifacts.apis.io/badger-maps/plans/badger-maps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/badger-maps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/badger-maps/rate-limits/badger-maps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/badger-maps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/badger-maps/finops/badger-maps-finops.yml
  title: ''
  type: FinOps
  url: finops/badger-maps-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.badgermapping.com/blog/
- group: other
  href: https://artifacts.apis.io/badger-maps/openapi/_original/badger-maps-apiary-blueprint.apib
  title: ''
  type: APIBlueprint
  url: openapi/_original/badger-maps-apiary-blueprint.apib
- group: design
  href: https://artifacts.apis.io/badger-maps/asyncapi/badger-maps-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/badger-maps-webhooks.yml
- group: design
  href: https://artifacts.apis.io/badger-maps/conventions/badger-maps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/badger-maps-conventions.yml
- group: design
  href: https://artifacts.apis.io/badger-maps/errors/badger-maps-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/badger-maps-error-codes.yml
- group: design
  href: https://artifacts.apis.io/badger-maps/data-model/badger-maps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/badger-maps-data-model.yml
- group: design
  href: https://artifacts.apis.io/badger-maps/lifecycle/badger-maps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/badger-maps-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.badgermapping.com/
- group: design
  href: https://artifacts.apis.io/badger-maps/conformance/badger-maps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/badger-maps-conformance.yml
- group: start
  href: https://artifacts.apis.io/badger-maps/sandbox/badger-maps-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/badger-maps-sandbox.yml
- group: build
  href: https://artifacts.apis.io/badger-maps/packages/badger-maps-packages.yml
  title: ''
  type: Packages
  url: packages/badger-maps-packages.yml
- group: agent
  href: https://artifacts.apis.io/badger-maps/mcp/badger-maps-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/badger-maps-mcp.yml
- group: agent
  href: https://artifacts.apis.io/badger-maps/llms/badger-maps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/badger-maps-llms.txt
- group: agent
  href: https://artifacts.apis.io/badger-maps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://badgerupdatedapi.docs.apiary.io/
- group: docs
  title: ''
  type: APIReference
  url: https://badgerupdatedapi.docs.apiary.io/#reference
- group: start
  title: ''
  type: GettingStarted
  url: https://badgerupdatedapi.docs.apiary.io/#introduction/authorization
- group: operate
  title: ''
  type: Support
  url: https://www.badgermapping.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.badgermapping.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.badgermapping.com/free-trial/
- group: start
  title: ''
  type: Login
  url: https://www.badgermapping.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.badgermapping.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.badgermapping.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/badger-maps/terms/badger-maps-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/badger-maps-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/badger-maps/privacy/badger-maps-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/badger-maps-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/badger-maps/eligibility/badger-maps-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/badger-maps-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/badger-maps/ai-preferences/badger-maps-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/badger-maps-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/badger-maps/data-license/badger-maps-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/badger-maps-data-license.yml
created: '2026-07-04'
description: Badger Maps is field sales route planning, mapping, and CRM software for outside sales and field teams - it optimizes daily driving routes, maps and filters accounts on a territory, captures check-ins, and reports on rep activity. Badger Maps also exposes a token-authenticated REST API (base https://badgerapis.badgermapping.com/api/2) that lets teams programmatically manage accounts (customers), account locations, routes, check-ins, and users, and sync data with CRMs and other systems. API/Developer Key access is included with paid plans (max 25k requests per day, per team); the key must be enabled by contacting Badger Maps support.
finops:
- has_sources: true
  method: derived
  name: Badger Maps Finops
  primary_unit: user, billed annually
  service_category: ''
  slug: badger-maps-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/badger-maps.png
layout: provider
modified: '2026-08-13'
name: Badger Maps
nav: Providers
network: true
overview: 'Badger Maps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Check-Ins API, Locations API, and 2 more. Tagged areas include Field Sales, Route Planning, Mapping, CRM, and Sales Enablement.


  The Badger Maps catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Badger Maps'' developer surface includes authentication, documentation, engineering blog, sandbox, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: Badger Maps Plans Pricing
  plan_count: 8
  slug: badger-maps-plans-pricing
- name: Badger Maps Price Estimates
  plan_count: 0
  slug: badger-maps-price-estimates
random_paper: 11
rate_limits:
- limit_count: 3
  name: Badger Maps Rate Limits
  slug: badger-maps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Badger Maps API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: badger-maps-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.43
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 61.3
    developer_ergonomics: 47.1
    discoverability: 66.1
    operational_transparency: 54.8
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/badger-maps/badger-maps-2026-07-25T202239.png
security:
- kind: authentication
  name: Badger Maps Authentication
  slug: badger-maps-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Badger Maps Domain Security
  slug: badger-maps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Authenticate to Badger Maps and resolve custom field mappings
  slug: badger-maps-authenticate-and-map-fields
  url: https://artifacts.apis.io/badger-maps/skills/badger-maps-authenticate-and-map-fields.md
- name: Log and review Badger Maps check-ins
  slug: badger-maps-log-and-review-check-ins
  url: https://artifacts.apis.io/badger-maps/skills/badger-maps-log-and-review-check-ins.md
- name: Read Badger Maps routes and correct account locations
  slug: badger-maps-read-routes-and-fix-locations
  url: https://artifacts.apis.io/badger-maps/skills/badger-maps-read-routes-and-fix-locations.md
- name: Sync accounts into Badger Maps from a CRM or list
  slug: badger-maps-sync-accounts-from-crm
  url: https://artifacts.apis.io/badger-maps/skills/badger-maps-sync-accounts-from-crm.md
slug: badger-maps
tags:
- Field Sales
- Route Planning
- Mapping
- CRM
- Sales Enablement
- Territory Management
website: https://www.badgermapping.com
---
