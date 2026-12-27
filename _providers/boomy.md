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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/boomy/plans/boomy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boomy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boomy/rate-limits/boomy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boomy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boomy/finops/boomy-finops.yml
  title: ''
  type: FinOps
  url: finops/boomy-finops.yml
- group: auth
  href: https://artifacts.apis.io/boomy/security/boomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boomy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boomy.com/
- group: start
  title: ''
  type: Signup
  url: https://boomy.com/sign-up
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.boomy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boomy.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boomy.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://help.boomy.com/
- group: other
  title: ''
  type: Notes
  url: ''
created: '2026-05-23'
description: Boomy is a consumer-facing generative music platform that lets anyone create original AI songs in a browser or mobile app and release them to Spotify, Apple Music, Amazon Music, TikTok, YouTube, and other DSPs with Boomy collecting and paying out streaming royalties. Boomy does not publish a public, self-serve developer API; integrations and partner arrangements (DSP distribution, licensing) are handled directly by the Boomy team rather than through a documented public API surface.
finops:
- has_sources: false
  method: generated
  name: Boomy Finops
  primary_unit: ''
  service_category: API
  slug: boomy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boomy.png
layout: provider
modified: '2026-07-25'
name: Boomy
nav: Providers
network: true
overview: 'Boomy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Music, Generative, Consumer, Streaming Distribution, and Royalties.


  Boomy''s developer surface includes signup flow and 9 more developer resources.'
plans:
- name: Boomy Plans Pricing
  plan_count: 1
  slug: boomy-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Boomy Rate Limits
  slug: boomy-rate-limits
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 17.9
      score: 5.6
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.04
  coverage:
    artifact_dirs: 6
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boomy/boomy-2026-06-20T173609.png
security:
- kind: domain-security
  name: Boomy Domain Security
  slug: boomy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: boomy
tags:
- AI Music
- Generative
- Consumer
- Streaming Distribution
- Royalties
- Web App
- Mobile App
website: https://boomy.com/
---
