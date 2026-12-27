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
  href: https://artifacts.apis.io/viva-translate/security/viva-translate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viva-translate-domain-security.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/just-an-experiment/viva-translate/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/just-an-experiment/viva-translate/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ai-learning-tools/viva-translate/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/just-an-experiment/viva-translate/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.vivatranslate.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/just-an-experiment
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/just-an-experiment/viva-translate
- group: commercial
  href: https://artifacts.apis.io/viva-translate/data-license/viva-translate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viva-translate-data-license.yml
created: '2026-07-17'
description: Viva Translate is an AI-powered real-time translation platform that acts as a personal meeting analyst, delivering live translation, transcription, automatic summaries, and action items across Google Meet, Microsoft Teams, and Zoom. Reported usage spans 1M+ minutes translated, 20+ countries, and 1.8k+ companies. The company ships a consumer/B2B product (no public developer API, SDK, or developer portal at this time) and has open-sourced its browser-based translation tooling as a Chrome extension that consumes third-party DeepL, Gladia, and OpenAI APIs. Surfaced as a portfolio company of general-catalyst and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/viva-translate.png
layout: provider
modified: '2026-07-21'
name: Viva Translate
nav: Providers
network: true
overview: Viva Translate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Translation, Real-Time Translation, Transcription, and Meetings.
random_paper: 17
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    - against: base
      contribution: 4.23
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 7.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viva-translate/viva-translate-2026-09-02T170126.png
security:
- kind: domain-security
  name: Viva Translate Domain Security
  slug: viva-translate-domain-security
  summary_line: DNSSEC · DMARC
slug: viva-translate
tags:
- Company
- Translation
- Real-Time Translation
- Transcription
- Meetings
- Artificial Intelligence
- Localization
- Speech-to-Text
website: https://www.vivatranslate.com
---
