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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: A cloud-based text-to-speech API. When using the API from within your software or application, you simply send text to the ReadSpeaker speechCloud API servers and receive audio data in the file format
  name: ReadSpeaker Speech Cloud API
  slug: speechcloud-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/readspeaker/plans/readspeaker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/readspeaker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/readspeaker/rate-limits/readspeaker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/readspeaker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/readspeaker/finops/readspeaker-finops.yml
  title: ''
  type: FinOps
  url: finops/readspeaker-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.readspeaker.com/
- group: auth
  href: https://artifacts.apis.io/readspeaker/security/readspeaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readspeaker-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReadSpeaker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/readspeaker
- group: start
  title: ''
  type: Portal
  url: https://www.readspeaker.com/
- group: other
  title: ''
  type: Products
  url: https://www.readspeaker.com/products/
- group: operate
  title: ''
  type: Support
  url: https://www.readspeaker.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.readspeaker.com/blog/
- group: company
  title: ''
  type: About
  url: https://www.readspeaker.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://www.readspeaker.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.readspeaker.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/readspeaker/privacy/readspeaker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/readspeaker-privacy-policy.yml
coverage:
  checked: '2026-12-20'
  detail: SpeechCloud API documentation provides details but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.readspeaker.com/products/speechcloud-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-06'
description: ReadSpeaker provides text-to-speech (TTS) cloud and embedded solutions used to add voice to websites, mobile apps, e-learning, transportation systems, and more. The speechCloud API converts text into high-quality audio in multiple languages and voices that can be returned in formats such as MP3 for use within applications.
finops:
- has_sources: false
  method: generated
  name: ReadSpeaker Finops
  primary_unit: request
  service_category: API
  slug: readspeaker-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/readspeaker.png
layout: provider
modified: '2026-04-28'
name: ReadSpeaker
nav: Providers
network: true
overview: 'ReadSpeaker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Text-to-Speech, Speech, Audio, Voice, and Artificial Intelligence.


  ReadSpeaker''s developer surface includes developer portal, support, engineering blog, and 12 more developer resources.'
plans:
- name: ReadSpeaker Plans Pricing
  plan_count: 3
  slug: readspeaker-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: ReadSpeaker Rate Limits
  slug: readspeaker-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 17.9
      score: 6.6
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/readspeaker/readspeaker-2026-06-20T192643.png
security:
- kind: domain-security
  name: ReadSpeaker Domain Security
  slug: readspeaker-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: readspeaker
tags:
- Text-to-Speech
- Speech
- Audio
- Voice
- Artificial Intelligence
- Accessibility
website: https://www.readspeaker.com/
---
