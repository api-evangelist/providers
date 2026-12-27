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
api_count: 1
apis:
- description: TranscribeText provides AI-powered transcription via a web interface. The API is documented on the website but no machine‑readable contract is published.
  name: Transcribe Text API
  slug: transcribe-text-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/transcribetext-com/plans/transcribetext-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcribetext-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/transcribetext-com/llms/transcribetext-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcribetext-com-llms.txt
- group: other
  href: https://artifacts.apis.io/transcribetext-com/hosts/transcribetext-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcribetext-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcribetext-com/vendors/transcribetext-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcribetext-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcribetext.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://transcribetext.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcribetext.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://transcribetext.com/changelog
- group: auth
  href: https://artifacts.apis.io/transcribetext-com/security/transcribetext-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcribetext-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcribetext.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://transcribetext.com/upgrade
- group: company
  title: ''
  type: About
  url: https://transcribetext.com/about
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation pages are public but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://transcribetext.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TranscribeText provides a free online AI-powered audio and video transcription service. Its mission is to make transcription simple, fast, and accessible for everyone worldwide, offering a web-based tool that converts speech to text with high accuracy and supports multiple languages.
image: https://transcribetext.com/static/transcription-preview.jpg?v=1788651028
layout: provider
modified: '2026-11-26'
name: Transcribe Text
nav: Providers
network: true
overview: 'Transcribe Text is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transcription, Artificial Intelligence, Audio, Video, and Free.


  Transcribe Text''s developer surface includes changelog, pricing, and 10 more developer resources.'
plans:
- name: Transcribe Text Plans Pricing
  plan_count: 3
  slug: transcribetext-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transcribe Text Domain Security
  slug: transcribetext-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transcribetext-com
tags:
- Transcription
- Artificial Intelligence
- Audio
- Video
- Free
website: https://transcribetext.com/
---
