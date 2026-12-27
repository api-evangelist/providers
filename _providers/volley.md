---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.volleygames.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.weekend.com/volleygames — a different registrable domain (volleygames.com -> weekend.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/volley/security/volley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volley-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.volleygames.com/
- group: company
  title: ''
  type: About
  url: https://www.volleygames.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.volleygames.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.volleygames.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.volleygames.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.volleygames.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/volley/terms/volley-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/volley-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/volley/privacy/volley-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/volley-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/volley/eligibility/volley-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/volley-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/volley/ai-preferences/volley-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/volley-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/volley/data-license/volley-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/volley-data-license.yml
created: '2026-07-17'
description: Volley is a San Francisco voice-AI entertainment company, backed by Lightspeed Venture Partners, that builds voice-controlled and connected-TV games. Its catalog includes hits such as Song Quiz, Yes Sire, and officially licensed titles like Jeopardy!, Wheel of Fortune, and Family Feud, playable on Amazon Alexa, Google Assistant, Roku, Fire TV, LG, and Samsung TVs. The company is rebranding its consumer surface as "Weekend." Volley operates as a consumer entertainment product studio and does not publish a public developer API; this profile captures its identity and public web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volley.png
layout: provider
modified: '2026-07-21'
name: Volley
nav: Providers
network: true
overview: 'Volley is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice, Games, Entertainment, and Smart Speaker.


  Volley''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance: null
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
screenshot: https://apis.io/screenshots/volley/volley-2026-09-02T170214.png
security:
- kind: domain-security
  name: Volley Domain Security
  slug: volley-domain-security
  summary_line: TLSv1.3 · HSTS
slug: volley
tags:
- Company
- Voice
- Games
- Entertainment
- Smart Speaker
- Connected TV
- Artificial Intelligence
- Consumer
website: https://www.volleygames.com/
---
