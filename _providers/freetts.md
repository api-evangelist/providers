---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST/JSON API for text-to-speech synthesis, audio and SRT subtitle download, and voice listing. Uses x-api-key header auth. Endpoints: POST /api/v1/tts, GET /api/audio/{file_id}, GET /api/srt/{file_id'
  name: FreeTTS REST API
  slug: freetts-rest-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/freetts/mcp/freetts-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/freetts-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/freetts/rate-limits/freetts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freetts-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.freetts.org/
- group: auth
  href: https://artifacts.apis.io/freetts/security/freetts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freetts-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://freetts.org/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://freetts.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://freetts.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freetts.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freetts.org/privacy
- group: operate
  title: ''
  type: Support
  url: https://freetts.org/contact
- group: company
  title: ''
  type: Blog
  url: https://freetts.org/blog
- group: agent
  href: https://artifacts.apis.io/freetts/llms/freetts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freetts-llms.txt
- group: build
  href: https://artifacts.apis.io/freetts/packages/freetts-packages.yml
  title: ''
  type: Packages
  url: packages/freetts-packages.yml
- group: commercial
  href: https://artifacts.apis.io/freetts/plans/freetts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freetts-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freetts/lifecycle/freetts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/freetts-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/freetts/conformance/freetts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freetts-conformance.yml
- group: design
  href: https://artifacts.apis.io/freetts/components/freetts-components.yml
  title: ''
  type: Components
  url: components/freetts-components.yml
- group: commercial
  href: https://artifacts.apis.io/freetts/terms/freetts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freetts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freetts/privacy/freetts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freetts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freetts/eligibility/freetts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freetts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freetts/ai-preferences/freetts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freetts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/freetts/data-license/freetts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freetts-data-license.yml
created: '2026-08-28'
description: 'Cloud text-to-speech / AI voice service (freetts.org) offering neural voices across 75+ languages via a small REST/JSON API, plus speech-to-text, AI video and voiceover, audiobook generation, an SRT subtitle surface, and first-party Chrome, Edge and Firefox extensions. Built and operated by Outline Technologies (outline.ad), bootstrapped, founded 2025, hosted on Hetzner in Falkenstein DE behind Cloudflare. The API is a proxy over third-party neural TTS: the live GET /api/voices catalogue probed 2026-08-28 returned 1,410 voices across 152 locales sourced from Google (788), Microsoft Edge (318) and Microsoft Azure (304), of which the 318 Edge voices are the free tier. FreeTTS publishes no OpenAPI, no apis.json, no MCP server and no agent card.'
finops:
- has_sources: true
  method: derived
  name: FreeTTS Finops
  primary_unit: subscription
  service_category: ''
  slug: freetts-finops
  template: false
image: https://freetts.org/images/og-image.webp
json_schemas:
- name: FreeTTS Voice
  property_count: 15
  slug: freetts-voice
layout: provider
modified: '2026-08-28'
name: FreeTTS
nav: Providers
network: true
overview: 'FreeTTS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Text-to-Speech, Speech Synthesis, AI Voice, Audio, and Media.


  FreeTTS''s developer surface includes pricing, signup flow, support, engineering blog, and 18 more developer resources.'
plans:
- name: FreeTTS Plans Pricing
  plan_count: 3
  slug: freetts-plans-pricing
- name: FreeTTS Price Estimates
  plan_count: 0
  slug: freetts-price-estimates
random_paper: 5
rate_limits:
- limit_count: 5
  name: FreeTTS Rate Limits
  slug: freetts-rate-limits
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 43.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 69.4
    catalog_earned_first_party: 24.0
    catalog_gap: 45.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 43.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freetts/freetts-2026-09-02T145541.png
security:
- kind: authentication
  name: FreeTTS Authentication
  slug: freetts-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FreeTTS Domain Security
  slug: freetts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freetts
tags:
- Text-to-Speech
- Speech Synthesis
- AI Voice
- Audio
- Media
- Accessibility
- Speech-to-Text
- Content Creation
- Developer Tools
website: https://www.freetts.org/
---
