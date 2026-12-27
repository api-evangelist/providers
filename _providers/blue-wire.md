---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/blue-wire/plans/blue-wire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blue-wire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blue-wire/rate-limits/blue-wire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blue-wire-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/blue-wire/security/blue-wire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-wire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluewirepods.com
- group: operate
  title: ''
  type: Support
  url: https://bluewirepods.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bluewirepods.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluewirepods.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://bluewirepods.com/news
- group: agent
  href: https://artifacts.apis.io/blue-wire/llms/blue-wire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blue-wire-llms.txt
- group: commercial
  href: https://artifacts.apis.io/blue-wire/terms/blue-wire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-wire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-wire/privacy/blue-wire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blue-wire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blue-wire/eligibility/blue-wire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-wire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blue-wire/ai-preferences/blue-wire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blue-wire-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blue-wire/data-license/blue-wire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blue-wire-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: Blue Wire sells podcast advertising inventory and creator services from a Webflow-published marketing site; the 430-URL sitemap contains only posts, shows, team and jobs pages, and api./developer./docs.bluewirepods.com are all NXDOMAIN.
  evidence:
  - status: 404
    url: https://bluewirepods.com/developers
  - status: 404
    url: https://bluewirepods.com/openapi.json
  - status: 404
    url: https://bluewirepods.com/.well-known/agent-card.json
  - status: 200
    url: https://bluewirepods.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: Blue Wire is a podcast network and monetization platform built for independent sports content creators, positioning itself as "The Monetization Engine for Sports Creators." The company provides sales, marketing, distribution, and operational support so creators can focus on producing content while Blue Wire handles ad sales and sponsorship coordination across a network of 200+ shows and 500+ creators reaching hundreds of millions of listeners. Backed by 500 Global. Blue Wire operates as a media and advertising business and does not publish a public developer API; this profile captures its company identity and domain-security posture within the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blue-wire.png
layout: provider
modified: '2026-08-10'
name: Blue Wire
nav: Providers
network: true
overview: 'Blue Wire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Podcasts, Media, Sports, and Advertising.


  Blue Wire''s developer surface includes support, engineering blog, and 12 more developer resources.'
plans:
- name: Blue Wire Plans Pricing
  plan_count: 0
  slug: blue-wire-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Blue Wire Rate Limits
  slug: blue-wire-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-wire/blue-wire-2026-07-25T203442.png
security:
- kind: domain-security
  name: Blue Wire Domain Security
  slug: blue-wire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blue-wire
tags:
- Company
- Podcasts
- Media
- Sports
- Advertising
- Monetization
- Content Creators
website: https://bluewirepods.com
---
