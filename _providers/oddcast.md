---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Vocalware is Oddcast's cloud text-to-speech service. It exposes a pay-as-you-go HTTP/REST API (suitable for mobile and server-side/standalone apps) and a JavaScript/HTML5 API (for in-browser playback)
  name: Vocalware Text-to-Speech API
  slug: vocalware-text-to-speech-api
- description: SitePal is Oddcast's AI avatar platform. Speaking characters are embedded on a web page or app and controlled at runtime through a JavaScript (VHost) API with methods such as sayText, sayAudio, sayAI,
  name: SitePal Avatar API
  slug: sitepal-avatar-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://oddcast.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.vocalware.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.vocalware.com/support/javascript
- group: docs
  title: ''
  type: APIReference
  url: https://www.vocalware.com/support/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sitepal.com/guide
- group: operate
  title: ''
  type: Support
  url: https://www.vocalware.com/support/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vocalware.com/index/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.vocalware.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://www.vocalware.com/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oddcast.com/term-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oddcast.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/oddcast/authentication/oddcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oddcast-authentication.yml
- group: design
  href: https://artifacts.apis.io/oddcast/conventions/oddcast-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oddcast-conventions.yml
- group: design
  href: https://artifacts.apis.io/oddcast/components/oddcast-components.yml
  title: ''
  type: Components
  url: components/oddcast-components.yml
- group: agent
  href: https://artifacts.apis.io/oddcast/llms/oddcast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oddcast-llms.txt
- group: auth
  href: https://artifacts.apis.io/oddcast/security/oddcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddcast-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oddcast/terms/oddcast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oddcast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oddcast/privacy/oddcast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oddcast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oddcast/eligibility/oddcast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oddcast-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oddcast/data-license/oddcast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oddcast-data-license.yml
created: '2026-07-17'
description: 'Oddcast is a New York-based creative media technology company that builds speaking-character, avatar, and text-to-speech products for agencies, brands, business, and education. For developers it operates two API-driven products: Vocalware, a pay-as-you-go cloud text-to-speech service exposed as an HTTP/REST API and a JavaScript/HTML5 API with hundreds of voices across more than thirty languages; and SitePal, an AI avatar platform whose speaking characters are embedded and controlled at runtime through a JavaScript (VHost) API for speech, facial expression, background, and AI-assistant integration. Both products are self-service with free trials, per-stream/per-download pricing, and published developer references.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oddcast.png
layout: provider
modified: '2026-07-20'
name: Oddcast
nav: Providers
network: true
overview: 'Oddcast is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Text-to-Speech, Speech Synthesis, Avatars, and Voice.


  Oddcast''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 13 more developer resources.'
random_paper: 18
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 27.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oddcast/oddcast-2026-08-07T185949.png
security:
- kind: authentication
  name: Oddcast Authentication
  slug: oddcast-authentication
  summary_line: apiKey/checksum · 2 schemes
- kind: domain-security
  name: Oddcast Domain Security
  slug: oddcast-domain-security
  summary_line: TLSv1.2 · DMARC
slug: oddcast
tags:
- Company
- Text-to-Speech
- Speech Synthesis
- Avatars
- Voice
- Media
- Creative Technology
- Education
- Developers
website: https://oddcast.com
---
