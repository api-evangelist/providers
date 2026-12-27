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
  url: https://instaread.co
- group: other
  title: Instaread Player (publisher audio widget)
  type: Product
  url: https://instaread.co/audio-player
- group: operate
  title: Help & Contact
  type: Support
  url: https://instaread.co/contact
- group: company
  title: The Nugget
  type: Blog
  url: https://thenugget.instaread.co
- group: start
  title: ''
  type: Login
  url: https://instaread.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instaread.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instaread.co/privacy
- group: agent
  href: https://artifacts.apis.io/instaread/llms/instaread-llms.txt
  title: Instaread llms.txt
  type: LLMsTxt
  url: llms/instaread-llms.txt
- group: build
  href: https://artifacts.apis.io/instaread/packages/instaread-packages.yml
  title: Instaread WordPress plugin
  type: Packages
  url: packages/instaread-packages.yml
- group: auth
  href: https://artifacts.apis.io/instaread/security/instaread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instaread-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/instaread/terms/instaread-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instaread-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instaread/privacy/instaread-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instaread-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instaread/eligibility/instaread-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instaread-eligibility.yml
created: '2026-07-17'
description: Instaread is a media and audio technology company with two products. Its consumer app delivers ~15-minute audio and text summaries of bestselling books across business, self-help, history, health, politics, and fiction on mobile, tablet, and desktop. Its publisher product, Instaread Player, is a free embeddable audio widget that uses AI text-to-speech (including custom voice cloning) to convert website articles, blogs, and newsletters into natural-sounding audio, monetized for publishers through programmatic audio advertising. The Player is used by 200+ brands, ships ADA/WCAG accessibility support, an analytics dashboard, podcast distribution, and a WordPress plugin, and works on Squarespace, Wix, Webflow, and custom sites via a single embed code. Instaread does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instaread.png
layout: provider
modified: '2026-07-19'
name: Instaread
nav: Providers
network: true
overview: 'Instaread is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audio, Text-to-Speech, Publishing, and Media.


  Instaread''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instaread/instaread-2026-07-25T222612.png
security:
- kind: domain-security
  name: Instaread Domain Security
  slug: instaread-domain-security
  summary_line: TLSv1.3 · DMARC
slug: instaread
tags:
- Company
- Audio
- Text-to-Speech
- Publishing
- Media
- Accessibility
- Book Summaries
- WordPress
website: https://instaread.co
---
