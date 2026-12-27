---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'White-label AI travel agent that travel companies can embed on their own site, customized with brand voice, colors, and inventory. Marketed as a low-code / no-code deployment with commission share on '
  name: Layla for Brands (White Label)
  slug: layla-for-brands
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/layla-ai/security/layla-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/layla-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/layla-ai/security/layla-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layla-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layla.ai/
- group: company
  title: ''
  type: About
  url: https://layla.ai/about
- group: company
  title: ''
  type: Partners
  url: https://layla.ai/partners
- group: company
  title: ''
  type: Newsletter
  url: https://justasklayla.substack.com/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/layla-7376
- group: commercial
  href: https://artifacts.apis.io/layla-ai/plans/layla-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layla-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/layla-ai/rate-limits/layla-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/layla-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/layla-ai/finops/layla-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/layla-ai-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://layla.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://justasklayla.substack.com/feed
created: '2026-05-23'
description: Layla is an AI travel agent that plans trips conversationally, generating itineraries with flights, hotels, activities, and restaurants wired into real booking inventory from partners such as Booking.com and Skyscanner. The consumer product is at layla.ai; a Layla for Brands white-label offering lets travel companies embed an AI travel agent into their own site with their own branding and inventory.
finops:
- has_sources: false
  method: generated
  name: Layla AI Finops
  primary_unit: ''
  service_category: API
  slug: layla-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/layla-ai.png
layout: provider
modified: '2026-07-25'
name: Layla AI
nav: Providers
network: true
overview: 'Layla AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Travel, Itinerary Planning, Conversational AI, and White Label.


  Layla AI''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Layla AI Plans Pricing
  plan_count: 1
  slug: layla-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Layla AI Rate Limits
  slug: layla-ai-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 17.9
      score: 14.5
      weight: 0.15
    base: 9.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layla-ai/layla-ai-2026-06-20T184413.png
security:
- kind: domain-security
  name: Layla AI Domain Security
  slug: layla-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Layla AI Vulnerability Disclosure
  slug: layla-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: layla-ai
tags:
- Artificial Intelligence
- Travel
- Itinerary Planning
- Conversational AI
- White Label
- Booking
- Consumer
website: https://layla.ai/
---
