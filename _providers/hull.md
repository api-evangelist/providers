---
access_model:
  confidence: high
  label: Closed — platform shut down 31 December 2022
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.hull.io/pricing/
  - https://www.hull.io/faq/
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flat REST API for Hull's Customer Data Platform, addressing objects by ID under the /api/v1 prefix on a per-organization hullapp.io subdomain. Covers Users, Accounts, Events, Segments, organization/co
  name: Hull HTTP API
  slug: hull-http-api
artifact_total: 10
asyncapis:
- description: ''
  name: Hull Webhooks
  slug: hull-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.hull.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hull.io/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hull.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.hull.io/docs/reference/http_api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hull.io/docs/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.hull.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hull.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hull.io/pp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hull
- group: auth
  href: https://artifacts.apis.io/hull/authentication/hull-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hull-authentication.yml
- group: design
  href: https://artifacts.apis.io/hull/conventions/hull-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hull-conventions.yml
- group: design
  href: https://artifacts.apis.io/hull/errors/hull-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hull-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hull/lifecycle/hull-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hull-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hull.io/
- group: build
  href: https://artifacts.apis.io/hull/packages/hull-packages.yml
  title: ''
  type: Packages
  url: packages/hull-packages.yml
- group: build
  href: https://artifacts.apis.io/hull/packages/hull-packages.yml
  title: ''
  type: SDKs
  url: packages/hull-packages.yml
- group: design
  href: https://artifacts.apis.io/hull/data-model/hull-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hull-data-model.yml
- group: design
  href: https://artifacts.apis.io/hull/asyncapi/hull-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hull-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hull/mcp/hull-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hull-mcp.yml
- group: design
  href: https://artifacts.apis.io/hull/conformance/hull-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hull-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hull/llms/hull-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hull-llms.txt
- group: auth
  href: https://artifacts.apis.io/hull/security/hull-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hull-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.hull.io/faq/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changes.hull.io
- group: operate
  href: https://artifacts.apis.io/hull/changelog/hull-changelog.yml
  title: Hull changelog (captured)
  type: ChangeLog
  url: changelog/hull-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.hull.io/faq/
- group: commercial
  href: https://artifacts.apis.io/hull/plans/hull-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hull-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hull/rate-limits/hull-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hull-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/hull/sandbox/hull-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hull-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hull/security/hull-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hull-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hull.io/security/
- group: auth
  href: https://artifacts.apis.io/hull/security/hull-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hull-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hull.io/security/
created: '2026-07-17'
description: Hull is a real-time Customer Data Platform (CDP) that unifies customer data from every source — web, product, CRM, marketing and support tools, databases and files — into a single User and Account profile using claim-based identity resolution. It ingests, computes and enriches data through a data-lifecycle pipeline (Ingest / Compute / Notify), organizes people and companies into Segments, and syncs the resulting profiles out to more than fifty tools via Connectors ("ships"). Developers integrate through a flat HTTP API at https://{organization}.hullapp.io/api/v1 covering Users, Accounts, Events, Segments, Status and Bulk operations, plus first-party Node, browser, PHP and Ruby client libraries and an outgoing/incoming webhook surface. Hull was acquired by MessageBird (now Bird) and the platform was switched off at 09:00 ET on 31 December 2022, with all infrastructure decommissioned and customer data deleted; the marketing site and documentation remain published but the API host
  no longer answers.
finops:
- has_sources: true
  method: derived
  name: Hull Finops
  primary_unit: subscription
  service_category: ''
  slug: hull-finops
  template: false
image: https://www.hull.io/assets/images/logo/logo_dark@2x.png
layout: provider
modified: '2026-08-13'
name: Hull
nav: Providers
network: true
overview: 'Hull is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Data Platform, CDP, Identity Resolution, and Data Integration.


  The Hull catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Hull''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, authentication, support, and 26 more developer resources.'
plans:
- name: Hull Plans Pricing
  plan_count: 3
  slug: hull-plans-pricing
- name: Hull Price Estimates
  plan_count: 0
  slug: hull-price-estimates
random_paper: 37
rate_limits:
- limit_count: 2
  name: Hull Rate Limits
  slug: hull-rate-limits
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 15.1
      score: 27.7
      weight: 0.15
    base: 47.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 50.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 47.7
    discoverability: 73.2
    operational_transparency: 67.9
  previous_composite: 49.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hull/hull-2026-07-25T221636.png
security:
- kind: authentication
  name: Hull Authentication
  slug: hull-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Hull Domain Security
  slug: hull-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Hull Vulnerability Disclosure
  slug: hull-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Hull Trust Center
  slug: hull-trust-center
  summary_line: SOC 2 Type 2, GDPR, EU-US Privacy Shield, Penetration testing
slug: hull
tags:
- Company
- Customer Data Platform
- CDP
- Identity Resolution
- Data Integration
- Customer Data
- Marketing
- Real-Time
- iPaaS
- Analytics
website: https://www.hull.io
---
