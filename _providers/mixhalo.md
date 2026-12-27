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
- group: auth
  href: https://artifacts.apis.io/mixhalo/security/mixhalo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixhalo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mixhalo.com
- group: company
  title: ''
  type: About
  url: https://www.mixhalo.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.mixhalo.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mixhalo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mixhalo.com/privacy
created: '2026-07-17'
description: Mixhalo is an AI-enabled digital audio platform for live events that streams broadcast-quality speaker audio, real-time language interpretation, transcription, and summaries directly to attendees' smartphones, eliminating the need for silent-session headsets or dedicated receiver hardware. Its flagship product, Mixhalo Live, delivers low-latency multilingual audio into event apps, and it has partnered with Eventbase to offer an SDK for embedding the experience in client event applications. Mixhalo is now part of DeepL, extending DeepL's multilingual communication capabilities to in-person events. The company is backed by Cowboy Ventures. This profile currently exposes no public developer portal or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mixhalo.png
layout: provider
modified: '2026-07-20'
name: Mixhalo
nav: Providers
network: true
overview: 'Mixhalo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Audio, Live Events, and Translation.


  Mixhalo''s developer surface includes support and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.22
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mixhalo/mixhalo-2026-08-07T183821.png
security:
- kind: domain-security
  name: Mixhalo Domain Security
  slug: mixhalo-domain-security
  summary_line: DMARC
slug: mixhalo
tags:
- Company
- Consumer
- Audio
- Live Events
- Translation
- Interpretation
- Transcription
- Mobile
website: https://www.mixhalo.com
---
