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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://4dreplay.com/
- group: other
  title: ''
  type: Product
  url: https://4dist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://4dist.com/manual.html
- group: docs
  title: ''
  type: UserManual
  url: https://4dist.com/user-manual.html
- group: docs
  title: ''
  type: OperatorManual
  url: https://4dist.com/operator-manual.html
- group: operate
  title: ''
  type: Support
  url: https://4dist.com/contact.html
- group: start
  title: ''
  type: SignUp
  url: https://4dist.com/register.html
- group: start
  title: ''
  type: Login
  url: https://4dist.com/login.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://4dist.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://4dist.com/privacy.html
- group: other
  title: ''
  type: Copyright
  url: https://4dist.com/copyright.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/4dreplay
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/4DREPLAY
- group: other
  href: https://artifacts.apis.io/4dreplay/well-known/4dreplay-content-signals-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/4dreplay-content-signals-robots.txt
- group: auth
  href: https://artifacts.apis.io/4dreplay/security/4dreplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4dreplay-domain-security.yml
- group: design
  href: https://artifacts.apis.io/4dreplay/conformance/4dreplay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/4dreplay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/4dreplay/llms/4dreplay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4dreplay-llms.txt
- group: commercial
  href: https://artifacts.apis.io/4dreplay/terms/4dreplay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4dreplay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4dreplay/privacy/4dreplay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4dreplay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4dreplay/eligibility/4dreplay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4dreplay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/4dreplay/data-license/4dreplay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4dreplay-data-license.yml
created: '2026-08-02'
description: 4DReplay is a media technology company that builds multi-camera, time-slice ("bullet-time") video capture and replay systems for live sports, entertainment and events. Arrays of roughly 50 to 120 synchronized cameras — locked to within 1/10,000 of a second — are processed in real time to produce any-angle replay highlights within seconds of a play and deliver them to broadcast, mobile and OTT audiences. The product line spans 4DReplay (premium broadcast instant replay), 4DReplay+ / 4DLive (5G-based interactive multi-view live streaming with speed, angle and tracking overlays), and 4Dist, a browser-based interactive OTT platform that adds automated AI motion and swing analysis for academies, coaches and players. Founded in 2012 by Hongsu Jung and headquartered in San Mateo, California, with offices in Seoul and Tokyo, the company has worked with ESPN, NBC, CBS, FOX Sports, the NBA, MLB, NHL, the PGA Championship and the Olympics. As of August 2026 4DReplay publishes no public
  developer API, SDK, or machine-readable API contract; its surfaces are broadcast integrations and the consumer/operator 4Dist web and mobile apps.
image: https://4dist.com/og-image.png
layout: provider
modified: '2026-08-02'
name: 4DReplay
nav: Providers
network: true
overview: '4DReplay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Sports, Media, and Broadcasting.


  4DReplay''s developer surface includes documentation, support, signup flow, YouTube channel, and 17 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/4dreplay/4dreplay-2026-08-07T160703.png
security:
- kind: domain-security
  name: 4DReplay Domain Security
  slug: 4dreplay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 4dreplay
tags:
- Company
- Video
- Sports
- Media
- Broadcasting
- Streaming
- OTT
- Artificial Intelligence
- Computer Vision
- Entertainment
website: https://4dreplay.com/
---
