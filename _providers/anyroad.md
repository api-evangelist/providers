---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Anyroad Webhooks
  slug: anyroad-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.anyroad.com/blog
- group: design
  href: https://artifacts.apis.io/anyroad/asyncapi/anyroad-webhooks.yml
  title: AnyRoad Webhooks
  type: Webhooks
  url: asyncapi/anyroad-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/anyroad/security/anyroad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anyroad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anyroad/security/anyroad-trust-center.yml
  title: AnyRoad Trust Center (SOC 2, PCI DSS, GDPR)
  type: Compliance
  url: security/anyroad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anyroad/security/anyroad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anyroad-domain-security.yml
- group: operate
  title: AnyRoad Help Center
  type: Support
  url: https://help.anyroad.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anyroad.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.anyroad.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anyroad.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anyroad.com/privacy
- group: company
  title: ''
  type: Website
  url: https://anyroad.com
- group: commercial
  href: https://artifacts.apis.io/anyroad/terms/anyroad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anyroad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anyroad/privacy/anyroad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anyroad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anyroad/eligibility/anyroad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anyroad-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anyroad/data-license/anyroad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anyroad-data-license.yml
created: '2026-07-17'
description: AnyRoad is an experiential marketing and consumer-engagement platform that helps brands plan, manage, and measure live and virtual experiences such as events, brand activations, tours, tastings, retail experiences, classes, and memberships. Its products include Experience Manager for automated event operations, a Guest Experience layer for booking, ticketing, and personalized guest communication, and Atlas Insights for analytics and ROI measurement of experiential programs, plus customer data capture, post-event surveys, and loyalty/membership management. AnyRoad exposes integration flexibility through APIs, real-time webhooks, and report/dashboard exports to CRM, CDP, POS, ERP, marketing-automation, BI, and workflow-automation systems, and serves major alcohol, CPG, and retail brands across 90+ countries. Backed by 500 Global and a16z, it was added to the API Evangelist network for enrichment.
image: https://cdn.prod.website-files.com/64ebd7bdc5bc36abe2dcd6df/64ebd7bdc5bc36abe2dcd712_logo-anyroad.svg
layout: provider
modified: '2026-10-06'
name: Anyroad
nav: Providers
network: true
overview: 'Anyroad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Experiential Marketing, Event, Experience, and Ticketing.


  The Anyroad catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Anyroad''s developer surface includes engineering blog, support, pricing, and 12 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 29.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 29.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anyroad/anyroad-2026-07-25T200517.png
security:
- kind: domain-security
  name: Anyroad Domain Security
  slug: anyroad-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Anyroad Trust Center
  slug: anyroad-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: anyroad
tags:
- Company
- Experiential Marketing
- Event
- Experience
- Ticketing
- Consumer Engagement
- Analytics
- Webhook
website: https://anyroad.com
---
