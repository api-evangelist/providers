---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- description: JSON reporting API that lets Remerge advertisers pull daily (or hourly) campaign performance for their active campaigns into their own BI systems. A POST to /report with a start_date and end_date retu
  name: Remerge Reporting API
  slug: remerge-reporting-api
- description: Server-to-server ingestion API that Remerge clients and measurement partners use to forward data into the Remerge platform. A single GET endpoint at remerge.events/event accepts four documented payloa
  name: Remerge Event Tracking API
  slug: remerge-event-tracking-api
artifact_total: 10
asyncapis:
- description: ''
  name: Remerge Webhooks
  slug: remerge-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.remerge.io
- group: operate
  title: ''
  type: Support
  url: https://help.remerge.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.remerge.io/blog-post
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/remerge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remerge.io/service-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remerge.io/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/remerge/security/remerge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/remerge-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.remerge.io/
- group: auth
  href: https://artifacts.apis.io/remerge/security/remerge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remerge-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.remerge.io/remerge-vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/remerge/security/remerge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remerge-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/remerge/llms/remerge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remerge-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.remerge.io/hc/en-us/categories/115000321013-Data-Exchange
- group: docs
  title: ''
  type: Documentation
  url: https://help.remerge.io/hc/en-us/sections/115000697994-API-Documentation
- group: docs
  title: ''
  type: APIReference
  url: https://help.remerge.io/hc/en-us/articles/115003440434-Remerge-Reporting-API
- group: start
  title: ''
  type: Login
  url: https://admin.remerge.io
- group: auth
  href: https://artifacts.apis.io/remerge/authentication/remerge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remerge-authentication.yml
- group: operate
  href: https://artifacts.apis.io/remerge/rate-limits/remerge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/remerge-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/remerge/errors/remerge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/remerge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/remerge/conventions/remerge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/remerge-conventions.yml
- group: design
  href: https://artifacts.apis.io/remerge/data-model/remerge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/remerge-data-model.yml
- group: design
  href: https://artifacts.apis.io/remerge/lifecycle/remerge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/remerge-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/remerge/packages/remerge-packages.yml
  title: ''
  type: Packages
  url: packages/remerge-packages.yml
- group: design
  href: https://artifacts.apis.io/remerge/conformance/remerge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remerge-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/remerge/plans/remerge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remerge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/remerge/asyncapi/remerge-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/remerge-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/remerge/terms/remerge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remerge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remerge/privacy/remerge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remerge-privacy-policy.yml
created: '2026-07-17'
description: 'Remerge is a mobile demand-side platform (DSP) specializing in app retargeting, re-engagement, and user acquisition for mobile apps. The Berlin-based company (Remerge GmbH) helps advertisers in gaming, e-commerce, and delivery build in-app audience segments, run programmatic re-engagement and acquisition campaigns across millions of ad placements, and validate results with incrementality measurement. Onboarding is account-managed rather than self-service, but Remerge does publish two documented HTTP APIs: a JSON Reporting API at api.remerge.io for pulling daily campaign performance into a client''s BI stack, and an Event Tracking API at remerge.events for forwarding in-app event, attribution, BI and SKAdNetwork data into Remerge. It operates an ISO/IEC 27001:2022-aligned ISMS and publishes a public Trust Center and vulnerability disclosure policy.'
finops:
- has_sources: true
  method: derived
  name: Remerge Finops
  primary_unit: ''
  service_category: ''
  slug: remerge-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remerge.png
layout: provider
modified: '2026-08-12'
name: Remerge
nav: Providers
network: true
overview: 'Remerge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Mobile, and Retargeting.


  The Remerge catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Remerge''s developer surface includes support, engineering blog, documentation, API reference, authentication, and 23 more developer resources.'
plans:
- name: Remerge Plans Pricing
  plan_count: 0
  slug: remerge-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Remerge Rate Limits
  slug: remerge-rate-limits
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 44.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 47.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remerge/remerge-2026-08-17T081511.png
security:
- kind: authentication
  name: Remerge Authentication
  slug: remerge-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Remerge Domain Security
  slug: remerge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Remerge Vulnerability Disclosure
  slug: remerge-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Remerge Trust Center
  slug: remerge-trust-center
  summary_line: ISO 27001, GDPR
slug: remerge
tags:
- Company
- Advertising
- AdTech
- Mobile
- Retargeting
- DSP
- User Acquisition
- Marketing
website: https://www.remerge.io
---
