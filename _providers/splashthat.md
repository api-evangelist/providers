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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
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
- baseURL: https://api.splashthat.com
  baseurl_source: declared
  description: REST API for the Splash event marketing platform. Enables programmatic management of events, guest (GroupContact) records, organization-level contacts, unsubscribes, event approval workflows, team man
  name: Splash API
  slug: splash-api
artifact_total: 10
asyncapis:
- description: ''
  name: Splashthat Webhooks
  slug: splashthat-webhooks
collections:
- collection_type: postman
  name: Splash API v2.2
  slug: postman-splashthat-api
common:
- group: commercial
  href: https://artifacts.apis.io/splashthat/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: commercial
  href: https://artifacts.apis.io/splashthat/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://splashthat.com
- group: auth
  href: https://artifacts.apis.io/splashthat/security/splashthat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splashthat-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.splashthat.com/
- group: operate
  title: ''
  type: Support
  url: https://support.splashthat.com/
- group: company
  title: ''
  type: Blog
  url: https://splashthat.com/blog
- group: company
  title: ''
  type: Press
  url: https://splashthat.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://splashthat.com/pricing
- group: operate
  title: ''
  type: Status
  url: https://status.cvent.com/
- group: build
  title: ''
  type: Integrations
  url: https://splashthat.com/platform/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://splashthat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://splashthat.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://splashthat.com/security
- group: operate
  title: ''
  type: RateLimits
  url: https://support.splashthat.com/hc/en-us/articles/13759878758541-What-is-API-rate-limiting-and-what-are-the-benefits-and-impacts
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.splashthat.com/
- group: build
  href: https://artifacts.apis.io/splashthat/postman/splashthat-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/splashthat-api.postman_collection.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SplashThat
- group: auth
  href: https://artifacts.apis.io/splashthat/authentication/splashthat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splashthat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/splashthat/scopes/splashthat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/splashthat-scopes.yml
- group: design
  href: https://artifacts.apis.io/splashthat/conventions/splashthat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splashthat-conventions.yml
- group: design
  href: https://artifacts.apis.io/splashthat/errors/splashthat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/splashthat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/splashthat/data-model/splashthat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/splashthat-data-model.yml
- group: design
  href: https://artifacts.apis.io/splashthat/lifecycle/splashthat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/splashthat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/splashthat/conformance/splashthat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splashthat-conformance.yml
- group: build
  href: https://artifacts.apis.io/splashthat/packages/splashthat-packages.yml
  title: ''
  type: Packages
  url: packages/splashthat-packages.yml
- group: agent
  href: https://artifacts.apis.io/splashthat/mcp/splashthat-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/splashthat-mcp.yml
- group: design
  href: https://artifacts.apis.io/splashthat/asyncapi/splashthat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/splashthat-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/splashthat/llms/splashthat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splashthat-llms.txt
created: '2026-06-13'
description: Splash is an event marketing platform that helps companies market, manage, and measure their live, virtual, and hybrid event programs. The Splash REST API enables brands and agencies to programmatically manage events, handle guest registration, process check-in, and pull event analytics. API access uses OAuth 2.0 client credentials and covers resources such as events, group contacts (guests), contacts, and ticketing.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/splashthat.png
jsonld:
- class_count: 14
  name: Splashthat Context
  property_count: 15
  slug: splashthat-context
layout: provider
modified: '2026-09-16'
name: Splash
nav: Providers
network: true
overview: 'Splash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Event Marketing, Event Management, Guest Registration, and Ticketing.


  The Splash catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 JSON-LD context.


  Splash''s developer surface includes documentation, support, engineering blog, pricing, status page, API reference, authentication, and 22 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 4
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
scopes:
- name: Splash Scopes
  scope_count: 1
  slug: splashthat-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    base: 39.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.0
    catalog_earned_first_party: 12.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 53.2
    developer_ergonomics: 39.1
    discoverability: 67.9
    operational_transparency: 21.4
  previous_composite: 42.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/splashthat/splashthat-2026-06-20T194323.png
security:
- kind: authentication
  name: Splash Authentication
  slug: splashthat-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Splash Domain Security
  slug: splashthat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: splashthat
tags:
- Event
- Event Marketing
- Event Management
- Guest Registration
- Ticketing
- Check-in
- Analytics
website: https://splashthat.com
---
