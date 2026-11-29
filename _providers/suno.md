---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Suno Agentic Access
  operation_count: 3
  slug: suno-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://docs.sunoapi.org/
  baseurl_source: declared
  description: Lyrics generation endpoints
  name: Suno Lyrics API
  slug: suno-lyrics-api
- baseURL: https://docs.sunoapi.org/
  baseurl_source: declared
  description: Music generation endpoints
  name: Suno Music API
  slug: suno-music-api
artifact_total: 12
collections:
- collection_type: open
  name: Suno API (sunoapi.org) Lyrics API
  slug: open-suno-lyrics-api
- collection_type: open
  name: Suno API (sunoapi.org) Lyrics Music API
  slug: open-suno-music-api
- collection_type: open
  name: Suno API (sunoapi.org)
  slug: open-suno
common:
- group: agent
  href: https://artifacts.apis.io/suno/agentic-access/suno-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suno-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/suno/security/suno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suno-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/suno/authentication/suno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suno-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/suno-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/suno-ai
- group: company
  title: ''
  type: Website
  url: https://suno.com/
- group: commercial
  href: https://artifacts.apis.io/suno/plans/suno-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suno-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/suno/rate-limits/suno-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/suno-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/suno/finops/suno-finops.yml
  title: ''
  type: FinOps
  url: finops/suno-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.sunoapi.org/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.suno.com/
- group: company
  title: ''
  type: AlternateWebsite
  url: https://www.suno.ai
- group: company
  title: ''
  type: About
  url: https://suno.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://suno.com/pricing
- group: other
  title: ''
  type: Studio
  url: https://suno.com/studio
- group: operate
  title: ''
  type: Help
  url: https://help.suno.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suno.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suno.com/privacy
- group: build
  title: ''
  type: GitHub
  url: https://github.com/suno-ai
- group: other
  title: ''
  type: Bark
  url: https://github.com/suno-ai/bark
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SunoMusic
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/suno-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SunoMusic
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/sunomusic
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@sunomusic
- group: company
  title: ''
  type: Careers
  url: https://suno.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://suno.com/contact
- group: commercial
  href: https://artifacts.apis.io/suno/terms/suno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suno/privacy/suno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suno/eligibility/suno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/suno/ai-preferences/suno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/suno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/suno/data-license/suno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/suno-data-license.yml
created: '2026-05-08'
description: Suno is an AI music generation platform creating full songs (vocals + instrumentation) from natural language prompts. As of May 2026 Suno does NOT publish a sanctioned developer API. Public integrations are served by third-party aggregators (sunoapi.org, AIMLAPI, etc.) that wrap reverse-engineered access; some operate with formal SLAs but carry legal/operational risk and are not endorsed by Suno.
finops:
- has_sources: true
  method: generated
  name: Suno Finops
  primary_unit: ''
  service_category: AI
  slug: suno-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/suno.png
layout: provider
modified: '2026-08-08'
name: Suno
nav: Providers
network: true
overview: 'Suno publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Lyrics API and Music API. Tagged areas include Artificial Intelligence, Music Generation, Audio, Generative, and Text-to-Speech.


  The Suno catalog on APIs.io includes 1 Spectral governance ruleset.


  Suno''s developer surface includes authentication, engineering blog, pricing, GitHub presence, YouTube channel, and 27 more developer resources.'
plans:
- name: Suno Plans Pricing
  plan_count: 2
  slug: suno-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Suno Rate Limits
  slug: suno-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Suno API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: suno-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 17.9
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.77
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 19.0
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/suno/suno-2026-06-20T194658.png
security:
- kind: authentication
  name: Suno Authentication
  slug: suno-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Suno Domain Security
  slug: suno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: suno
tags:
- Artificial Intelligence
- Music Generation
- Audio
- Generative
- Text-to-Speech
- Music
website: https://suno.com/
---
