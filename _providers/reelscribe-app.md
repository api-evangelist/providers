---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/reelscribe-app/plans/reelscribe-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reelscribe-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reelscribe-app/llms/reelscribe-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reelscribe-app-llms.txt
- group: other
  href: https://artifacts.apis.io/reelscribe-app/hosts/reelscribe-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reelscribe-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/reelscribe-app/vendors/reelscribe-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reelscribe-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://reelscribe.app/pricing
- group: auth
  href: https://artifacts.apis.io/reelscribe-app/security/reelscribe-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reelscribe-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reelscribe.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reelscribe.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reelscribe.app/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://reelscribe.app/api/mcp
  - status: 401
    url: https://reelscribe.app/v1/graphql
  - status: 200
    url: https://reelscribe.app/
  reason: partner-login
  state: gated
created: '2026-11-22'
description: ReelScribe is an AI-powered video transcription service that converts Instagram Reels, TikTok, YouTube, Facebook, Threads, LinkedIn, X, and Bluesky videos into searchable text. It provides transcripts with captions, hashtags, and speaker identification in over 99 languages, supporting bulk uploads and offering downloadable formats such as TXT, DOCX, SRT, VTT, JSON, and CSV. The platform targets creators, marketers, and researchers needing quick, accurate video-to-text conversion for content creation, SEO, and market analysis.
image: https://reelscribe.app/og-image.png
layout: provider
modified: '2026-11-22'
name: ReelScribe
nav: Providers
network: true
overview: 'ReelScribe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Transcription, Content Creation, and Marketing.


  ReelScribe''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: ReelScribe Plans Pricing
  plan_count: 6
  slug: reelscribe-app-plans-pricing
random_paper: 22
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReelScribe Domain Security
  slug: reelscribe-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reelscribe-app
tags:
- Company
- Artificial Intelligence
- Video Transcription
- Content Creation
- Marketing
website: https://reelscribe.app/
---
