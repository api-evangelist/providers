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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/live-aware-labs/security/live-aware-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/live-aware-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/live-aware-labs/security/live-aware-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/live-aware-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liveaware.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.liveaware.io/
- group: start
  title: ''
  type: Login
  url: https://www.liveaware.io/login
- group: start
  title: ''
  type: SignUp
  url: https://www.liveaware.io/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liveaware.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liveaware.io/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.liveaware.io/
- group: build
  href: https://artifacts.apis.io/live-aware-labs/packages/live-aware-labs-packages.yml
  title: ''
  type: Packages
  url: packages/live-aware-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/live-aware-labs/packages/live-aware-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/live-aware-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/live-aware-labs/llms/live-aware-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/live-aware-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/live-aware-labs/terms/live-aware-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/live-aware-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/live-aware-labs/privacy/live-aware-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/live-aware-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/live-aware-labs/compliance/live-aware-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/live-aware-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/live-aware-labs/eligibility/live-aware-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/live-aware-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/live-aware-labs/ai-preferences/live-aware-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/live-aware-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/live-aware-labs/data-license/live-aware-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/live-aware-labs-data-license.yml
created: '2026-07-17'
description: Live Aware Labs (LIVE AWARE) is a virtual playtesting and player-insights lab for game studios and researchers. The platform consolidates gameplay footage, player feedback, and community discussion from sources such as Discord, Twitch, YouTube, and internal playtests into a single dashboard, then applies AI to surface trends, player sentiment, and critical feedback in real time. A PC-based SDK captures video, telemetry, and in-game events, with plugins for Unreal Engine and Unity and no-code integrations into Slack, Jira, Monday.com, and OBS. Live Aware Labs is backed by a16z and was added to the API Evangelist network as a venture-portfolio lead; this profile is enriched from the company's public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/live-aware-labs.png
layout: provider
modified: '2026-07-20'
name: Live Aware Labs
nav: Providers
network: true
overview: 'Live Aware Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Game Development, Playtesting, Player Analytics, and Game Analytics.


  Live Aware Labs'' developer surface includes signup flow and 17 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/live-aware-labs/live-aware-labs-2026-07-25T225407.png
security:
- kind: domain-security
  name: Live Aware Labs Domain Security
  slug: live-aware-labs-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Live Aware Labs Trust Center
  slug: live-aware-labs-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
slug: live-aware-labs
tags:
- Company
- Game Development
- Playtesting
- Player Analytics
- Game Analytics
- Video Telemetry
- Developer Tools
- Artificial Intelligence
website: https://www.liveaware.io/
---
