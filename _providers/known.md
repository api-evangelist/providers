---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  url: https://known.com
- group: agent
  href: https://artifacts.apis.io/known/llms/known-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/known-llms.txt
- group: auth
  href: https://artifacts.apis.io/known/security/known-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/known-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://known.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://known.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://known.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://known.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://known.com/privacy
- group: docs
  title: ''
  type: Guidelines
  url: https://known.com/guidelines
- group: commercial
  title: ''
  type: Legal
  url: https://known.com/legal
- group: company
  title: ''
  type: Careers
  url: https://known.com/careers
- group: other
  title: ''
  type: Branding
  url: https://known.com/brand
- group: other
  title: ''
  type: Overview
  url: https://known.com/readme
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/known
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dateknown
- group: other
  title: ''
  type: TikTok
  url: https://tiktok.com/@known
- group: commercial
  href: https://artifacts.apis.io/known/terms/known-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/known-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/known/privacy/known-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/known-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/known/eligibility/known-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/known-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/known/ai-preferences/known-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/known-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/known/data-license/known-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/known-data-license.yml
created: '2026-07-17'
description: Known is a voice-first, swipeless dating application founded in 2025 by Celeste Amadon and Asher Allen and headquartered in San Francisco, California. Instead of profiles, feeds, queues, and swiping, Known onboards users through a voice-AI interview and then sends one curated introduction at a time, with a 24-hour acceptance window on both sides. When both people accept, Known helps pick a restaurant that fits both sets of preferences and checks calendar availability, then collects a short post-date check-in to refine future matches. The company optimizes for in-person dates rather than engagement, and has raised $9.7M from Forerunner Ventures, NFX, and other investors. The product is iOS-only in the United States today, with waitlists for Android and for Apple users outside the US. Known publishes no public developer program, API, or SDKs; it does publish a first-party llms.txt describing the product for AI agents.
image: https://mstspgqzsxe5kj3q.public.blob.vercel-storage.com/images/og.jpg
layout: provider
modified: '2026-07-19'
name: Known
nav: Providers
network: true
overview: 'Known is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Dating, Mobile, and Voice AI.


  Known''s developer surface includes support, signup flow, legal docs, and 18 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/known/known-2026-07-25T224014.png
security:
- kind: domain-security
  name: Known Domain Security
  slug: known-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: known
tags:
- Company
- Consumer
- Dating
- Mobile
- Voice AI
- Artificial Intelligence
- Social
- iOS
website: https://known.com
---
