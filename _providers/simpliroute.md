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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for delivery visits, route plans, route optimization, vehicles, drivers, clients, invoices and lifecycle webhooks. Token-header authenticated, JSON over HTTPS, versioned at /v1.
  name: SimpliRoute API
  slug: simpliroute-api
artifact_total: 6
asyncapis:
- description: ''
  name: Simpliroute Webhooks
  slug: simpliroute-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://simpliroute.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simpliroute.com/en/development
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.simpliroute.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.simpliroute.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.simpliroute.com/#introduction
- group: operate
  title: ''
  type: Support
  url: https://help.simpliroute.com/en
- group: company
  title: ''
  type: Blog
  url: https://simpliroute.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simpliroute
- group: start
  title: ''
  type: SignUp
  url: https://app2.simpliroute.com/#/signup
- group: start
  title: ''
  type: Login
  url: https://app2.simpliroute.com/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simpliroute.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simpliroute.com/en/privacy-policy
- group: auth
  href: https://artifacts.apis.io/simpliroute/authentication/simpliroute-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpliroute-authentication.yml
- group: design
  href: https://artifacts.apis.io/simpliroute/conventions/simpliroute-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simpliroute-conventions.yml
- group: design
  href: https://artifacts.apis.io/simpliroute/errors/simpliroute-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/simpliroute-error-codes.yml
- group: design
  href: https://artifacts.apis.io/simpliroute/lifecycle/simpliroute-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simpliroute-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simpliroute/conformance/simpliroute-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpliroute-conformance.yml
- group: design
  href: https://artifacts.apis.io/simpliroute/data-model/simpliroute-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simpliroute-data-model.yml
- group: design
  href: https://artifacts.apis.io/simpliroute/asyncapi/simpliroute-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simpliroute-webhooks.yml
- group: build
  href: https://artifacts.apis.io/simpliroute/packages/simpliroute-packages.yml
  title: ''
  type: Packages
  url: packages/simpliroute-packages.yml
- group: build
  href: https://artifacts.apis.io/simpliroute/packages/simpliroute-packages.yml
  title: ''
  type: SDKs
  url: packages/simpliroute-packages.yml
- group: agent
  href: https://artifacts.apis.io/simpliroute/mcp/simpliroute-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/simpliroute-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simpliroute/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/simpliroute/security/simpliroute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpliroute-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/simpliroute/llms/simpliroute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpliroute-llms.txt
- group: commercial
  href: https://artifacts.apis.io/simpliroute/terms/simpliroute-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simpliroute-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simpliroute/privacy/simpliroute-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simpliroute-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simpliroute/eligibility/simpliroute-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simpliroute-eligibility.yml
created: '2026-07-17'
description: SimpliRoute is an AI-powered last-mile route optimization and delivery management platform, founded in Chile and operating across Latin America and beyond. Its REST API (base URL https://api.simpliroute.com/v1, authenticated with an Authorization Token header) lets developers create delivery and pickup visits, build daily plans, run the route-optimization engine over vehicles and deliveries, manage vehicles, drivers, couriers, clients, skills, zones and fleets, handle invoices, and subscribe to lifecycle webhooks (route started, on its way, checkout, route finished). First-party Node/TypeScript and Python SDKs are published under the github.com/simpliroute organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simpliroute.png
layout: provider
modified: '2026-07-21'
name: Simpliroute
nav: Providers
network: true
overview: 'Simpliroute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Route Optimization, Last Mile Delivery, and Delivery Management.


  The Simpliroute catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Simpliroute''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 21 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 37.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 38.5
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simpliroute/simpliroute-2026-09-02T155548.png
security:
- kind: authentication
  name: Simpliroute Authentication
  slug: simpliroute-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Simpliroute Domain Security
  slug: simpliroute-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Create delivery visits and optimize routes
  slug: simpliroute-create-visit-and-optimize
  url: https://artifacts.apis.io/simpliroute/skills/simpliroute-create-visit-and-optimize.md
- name: Track deliveries with webhooks and checkout
  slug: simpliroute-track-deliveries-webhooks
  url: https://artifacts.apis.io/simpliroute/skills/simpliroute-track-deliveries-webhooks.md
slug: simpliroute
tags:
- Company
- Logistics
- Route Optimization
- Last Mile Delivery
- Delivery Management
- Fleet Management
- Transportation
- Webhook
website: https://simpliroute.com
---
