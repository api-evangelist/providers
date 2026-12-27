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
  band: human-only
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://withjoy.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/joy/security/joy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withjoy.com
- group: commercial
  title: ''
  type: Pricing
  url: https://withjoy.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.withjoy.com
- group: company
  title: ''
  type: Blog
  url: https://withjoy.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withjoy.com/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.withjoy.com
- group: commercial
  href: https://artifacts.apis.io/joy/terms/joy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joy/privacy/joy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joy/eligibility/joy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/joy/ai-preferences/joy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/joy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/joy/data-license/joy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/joy-data-license.yml
created: '2026-07-17'
description: Joy (withjoy.com) is a consumer wedding and event planning platform that gives couples a free personalized wedding website, an all-in-one universal registry, guest list management, digital and printed save-the-dates and invitations, smart RSVP tools, hotel room blocks, and a companion mobile app. The company has since expanded into baby planning with Joy Baby. Joy is a business-to-consumer product and does not publish a public developer API, developer portal, SDKs, or OpenAPI specification; this profile therefore carries identity and link-property metadata and live security probes rather than machine-readable API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/joy.png
layout: provider
modified: '2026-10-06'
name: Joy
nav: Providers
network: true
overview: 'Joy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wedding, Event Planning, Consumer, and Registry.


  Joy''s developer surface includes pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joy/joy-2026-07-25T223249.png
security:
- kind: domain-security
  name: Joy Domain Security
  slug: joy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joy
tags:
- Company
- Wedding
- Event Planning
- Consumer
- Registry
- RSVP
- Mobile App
- Weddings
website: https://withjoy.com
---
