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
  - '{''url'': ''https://kapost.com/'', ''status'': 301, ''note'': ''declared website redirects to https://uplandsoftware.com:443/kapost/ — a different registrable domain (kapost.com -> uplandsoftware.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: false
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned REST Content API with 67 documented operations across content, collections, comments, reminders, tasks, visibility, ideas, initiatives, custom fields, content types, destinations, membership
  name: Kapost Content API
  slug: kapost-content-api
artifact_total: 9
asyncapis:
- description: ''
  name: Kapost Webhooks
  slug: kapost-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://kapost.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kapost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kapost.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kapost.com/content-api-responses
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.kapost.com/api-getting-started
- group: build
  title: ''
  type: Integrations
  url: https://apps.kapost.com/
- group: start
  title: ''
  type: Login
  url: https://app.kapost.com/users/sign_in
- group: operate
  title: ''
  type: Support
  url: https://support.uplandsoftware.com/portal/ss/login
- group: company
  title: ''
  type: Blog
  url: https://uplandsoftware.com/kapost/resources/blog/
- group: auth
  href: https://artifacts.apis.io/kapost/authentication/kapost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kapost-authentication.yml
- group: design
  href: https://artifacts.apis.io/kapost/asyncapi/kapost-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kapost-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kapost/conventions/kapost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kapost-conventions.yml
- group: build
  href: https://artifacts.apis.io/kapost/packages/kapost-packages.yml
  title: ''
  type: Packages
  url: packages/kapost-packages.yml
- group: auth
  href: https://artifacts.apis.io/kapost/security/kapost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapost-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kapost/llms/kapost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kapost-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uplandsoftware.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kapost
- group: start
  href: https://artifacts.apis.io/kapost/sandbox/kapost-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kapost-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kapost/components/kapost-components.yml
  title: ''
  type: Components
  url: components/kapost-components.yml
- group: design
  href: https://artifacts.apis.io/kapost/data-model/kapost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kapost-data-model.yml
- group: design
  href: https://artifacts.apis.io/kapost/conformance/kapost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kapost-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.uplandsoftware.com/
- group: auth
  href: https://artifacts.apis.io/kapost/security/kapost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kapost-trust-center.yml
- group: design
  href: https://artifacts.apis.io/kapost/lifecycle/kapost-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kapost-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/kapost/plans/kapost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kapost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kapost/rate-limits/kapost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kapost-rate-limits.yml
created: '2026-07-17'
description: Kapost is a content operations platform — now part of Upland Software — that lets B2B marketing teams plan, produce, distribute, and analyze content across the customer journey through its Canvas, Studio, Gallery, and Insights modules. Kapost exposes a versioned REST Content API (/api/v1) secured with HTTP Basic authentication using a per-user API token and returning JSON, plus outbound content webhooks (create/update/publish/delete), an XML-RPC interface, and a first-party WordPress plugin for publishing content from Kapost to WordPress sites. This profile was enriched from Kapost's live developer portal.
finops:
- has_sources: true
  method: derived
  name: Kapost Finops
  primary_unit: subscription
  service_category: ''
  slug: kapost-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kapost.png
layout: provider
modified: '2026-08-13'
name: Kapost
nav: Providers
network: true
overview: 'Kapost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Content Operations, Content Marketing, Content Management, Marketing, and Sales Enablement.


  The Kapost catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Kapost''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 19 more developer resources.'
plans:
- name: Kapost Plans Pricing
  plan_count: 5
  slug: kapost-plans-pricing
- name: Kapost Price Estimates
  plan_count: 0
  slug: kapost-price-estimates
random_paper: 18
rate_limits:
- limit_count: 0
  name: Kapost Rate Limits
  slug: kapost-rate-limits
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 46.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 46.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kapost/kapost-2026-07-25T223456.png
security:
- kind: authentication
  name: Kapost Authentication
  slug: kapost-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kapost Domain Security
  slug: kapost-domain-security
  summary_line: TLSv1.2 · HSTS
- kind: trust-center
  name: Kapost Trust Center
  slug: kapost-trust-center
  summary_line: SOC 2 Type 2, SOC 1 Type 2, ISO/IEC 27001:2022, PCI DSS, CSA STAR Level 1, GDPR, CCPA, PIPEDA, GLBA, EU-US Data Privacy Framework, Swiss-US Data Privacy Framework, UK Extension to the EU-US Data Privacy Framework
slug: kapost
tags:
- Content Operations
- Content Marketing
- Content Management
- Marketing
- Sales Enablement
- Webhook
- REST API
- B2B
- Upland Software
website: https://kapost.com/
---
