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
  type: Website
  url: https://www.poppyflowers.com/
- group: company
  title: ''
  type: About
  url: https://www.poppyflowers.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.poppyflowers.com/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poppyflowers.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poppyflowers.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/poppy/security/poppy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poppy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/poppy/terms/poppy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/poppy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/poppy/privacy/poppy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poppy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/poppy/eligibility/poppy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/poppy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/poppy/ai-preferences/poppy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/poppy-ai-preferences.yml
created: '2026-07-17'
description: Poppy (poppyflowers.com) is an online, full-service wedding florist that designs, delivers, and sets up personalized floral arrangements for weddings across multiple US locations. Couples receive a custom floral proposal based on their style preferences, with bridal and bridesmaid bouquets, boutonnieres, ceremony installations, arches, reception centerpieces, and table arrangements, all delivered and installed on-site by Poppy's team. The company publishes pricing guidance (a $1,750 order minimum, ~$3,400 average spend, a $249 deposit to secure dates) and offers interest-free monthly payment plans and flexible modifications up to 60 days before the event. Poppy was surfaced as a portfolio company of Anthemis and Techstars and added to the API Evangelist network. As of this enrichment pass Poppy operates a consumer-facing website only and publishes no public API, developer portal, or technical documentation.
image: https://www.poppyflowers.com/_a2/61af92ae4e1c44f4663007cd/61f0c0e97c048f99810c7f02_In-Feed%20Instagram%201.jpg
layout: provider
modified: '2026-07-20'
name: Poppy
nav: Providers
network: true
overview: 'Poppy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flowers, Weddings, Florist, and E-Commerce.


  Poppy''s developer surface includes support and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poppy/poppy-2026-09-02T151744.png
security:
- kind: domain-security
  name: Poppy Domain Security
  slug: poppy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: poppy
tags:
- Company
- Flowers
- Weddings
- Florist
- E-Commerce
- Delivery
- Consumer
- Event
website: https://www.poppyflowers.com/
---
