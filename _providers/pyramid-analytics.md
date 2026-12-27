---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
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
api_count: 2
apis:
- description: Pyramid's main programmatic surface. All calls are HTTP POST against /API3/<section>/<method> on the customer's own Pyramid server, carrying a JSON body and a "paToken" security token in the HTTP head
  name: Pyramid REST API 3.0
  slug: pyramid-analytics-rest-api-3
- description: A client-side JavaScript API (PyramidEmbedClient) for embedding Pyramid content — hubs, discoveries, presentations, publications and the search bar — into third-party web applications, with its own em
  name: Pyramid Embed API
  slug: pyramid-analytics-embed-api
artifact_total: 8
asyncapis:
- description: ''
  name: Pyramid Analytics Webhooks
  slug: pyramid-analytics-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/pyramid-analytics/rate-limits/pyramid-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pyramid-analytics-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/pyramid-analytics/security/pyramid-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyramid-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pyramidanalytics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.pyramidanalytics.com/Content/Root/developer/reference/APIs/API%20Overview.htm
- group: docs
  title: ''
  type: Documentation
  url: https://help.pyramidanalytics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.pyramidanalytics.com/Content/Root/developer/reference/APIs/REST%20API/APIs%20and%20SDKs.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://help.pyramidanalytics.com/Content/Root/developer/reference/APIs/REST%20API/Using%20REST.htm
- group: operate
  title: ''
  type: Support
  url: https://www.pyramidanalytics.com/company/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.pyramidanalytics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pyramidanalytics.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pyramid-Analytics
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pyramidanalytics.com/decision-intelligence-platform/get-pricing/
- group: start
  title: ''
  type: Login
  url: https://customers.pyramidanalytics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pyramidanalytics.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pyramidanalytics.com/privacy-policy/
- group: operate
  title: ''
  type: Roadmap
  url: https://help.pyramidanalytics.com/Content/Root/Guides/general/Release%20Framework.htm
- group: operate
  href: https://artifacts.apis.io/pyramid-analytics/changelog/pyramid-analytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pyramid-analytics-changelog.yml
- group: design
  href: https://artifacts.apis.io/pyramid-analytics/lifecycle/pyramid-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pyramid-analytics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pyramid-analytics/lifecycle/pyramid-analytics-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pyramid-analytics-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/pyramid-analytics/packages/pyramid-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/pyramid-analytics-packages.yml
- group: build
  href: https://artifacts.apis.io/pyramid-analytics/packages/pyramid-analytics-packages.yml
  title: ''
  type: SDKs
  url: packages/pyramid-analytics-packages.yml
- group: design
  href: https://artifacts.apis.io/pyramid-analytics/conformance/pyramid-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pyramid-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pyramid-analytics/llms/pyramid-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pyramid-analytics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pyramid-analytics/plans/pyramid-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pyramid-analytics-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pyramid-analytics/asyncapi/pyramid-analytics-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pyramid-analytics-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pyramid-analytics/components/pyramid-analytics-components.yml
  title: ''
  type: Components
  url: components/pyramid-analytics-components.yml
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/pyramid-analytics-stock
- group: commercial
  href: https://artifacts.apis.io/pyramid-analytics/terms/pyramid-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pyramid-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pyramid-analytics/privacy/pyramid-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pyramid-analytics-privacy-policy.yml
created: '2026-08-26'
description: Pyramid Analytics is a decision intelligence software company whose platform unifies data preparation, business analytics and AI-assisted insight generation in a single environment, deployed either onto the customer's own infrastructure ("Pyramid Deployed") or hosted by Pyramid ("Pyramid Managed"). Its programmable surface is a POST-only REST API — API 3.0, documented as 234 methods across authentication, access, content, analytics, dataSources, tasks, notification and themes — together with a JavaScript Embed API for hosting Pyramid content inside third-party applications, Custom Visual and Workflow APIs, an OData feed that turns any Pyramid query into a consumable data source, and Swagger-generated client SDKs for Java, C#, JavaScript/TypeScript, Python and PHP. Because Pyramid runs inside each customer's own tenancy, the API base URL is the customer's own Pyramid server rather than a vendor-hosted host, and the SDK packages are distributed through the customer portal rather
  than public package registries.
finops:
- has_sources: true
  method: derived
  name: Pyramid Analytics Finops
  primary_unit: ''
  service_category: ''
  slug: pyramid-analytics-finops
  template: true
image: https://www.pyramidanalytics.com/wp-content/uploads/2022/02/pyramid-analytics.jpg
layout: provider
modified: '2026-08-26'
name: Pyramid Analytics
nav: Providers
network: true
overview: 'Pyramid Analytics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Business Intelligence, Decision Intelligence, Embedded Analytics, and Data Visualization.


  The Pyramid Analytics catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Pyramid Analytics'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 22 more developer resources.'
plans:
- name: Pyramid Analytics Plans Pricing
  plan_count: 2
  slug: pyramid-analytics-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Pyramid Analytics Rate Limits
  slug: pyramid-analytics-rate-limits
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 48.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 49.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pyramid-analytics/pyramid-analytics-2026-09-02T152358.png
security:
- kind: authentication
  name: Pyramid Analytics Authentication
  slug: pyramid-analytics-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Pyramid Analytics Domain Security
  slug: pyramid-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pyramid-analytics
tags:
- Analytics
- Business Intelligence
- Decision Intelligence
- Embedded Analytics
- Data Visualization
- Data Preparation
- Enterprise Software
- Reporting
website: https://www.pyramidanalytics.com/
---
