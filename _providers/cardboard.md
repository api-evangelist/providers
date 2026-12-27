---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://usecardboard.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.cardboard.ai/ — a different registrable domain (usecardboard.com -> cardboard.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 2.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cardboard/security/cardboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usecardboard.com
- group: commercial
  title: ''
  type: Pricing
  url: https://usecardboard.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://usecardboard.com/signup
- group: start
  title: ''
  type: Login
  url: https://usecardboard.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usecardboard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usecardboard.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://usecardboard.com/changelog
- group: operate
  href: https://artifacts.apis.io/cardboard/changelog/cardboard-changelog.yml
  title: Cardboard changelog (harvested)
  type: ChangeLog
  url: changelog/cardboard-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/cardboard/terms/cardboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardboard/privacy/cardboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardboard/eligibility/cardboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardboard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardboard/ai-preferences/cardboard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardboard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cardboard/data-license/cardboard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cardboard-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://usecardboard.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Cardboard is an agentic AI video editor that runs entirely in the browser. Users import raw footage and describe the edit in natural language — "make a 60-second recap", "cut this into ads" — and Cardboard cuts, captions, reframes (vertical/square/landscape), removes silences, generates and clones voiceovers, translates and dubs across languages, and composes a first draft on a real timeline the user can refine. It is built on multimodal LLMs plus WebGPU/WebCodecs to make a genuine non-linear editor possible in the browser, with real-time collaboration and frame-pinned comments. Cardboard was founded in the Y Combinator Winter 2026 batch and is a consumer/prosumer creative application; it does not currently publish a public developer API.
image: https://usecardboard.com/images/marketing/og-cover.jpg
layout: provider
modified: '2026-07-18'
name: Cardboard
nav: Providers
network: true
overview: 'Cardboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Editing, Artificial Intelligence, Video, and Creative Tools.


  Cardboard''s developer surface includes pricing, signup flow, changelog, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardboard/cardboard-2026-07-25T204509.png
security:
- kind: domain-security
  name: Cardboard Domain Security
  slug: cardboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardboard
tags:
- Company
- Video Editing
- Artificial Intelligence
- Video
- Creative Tools
- Media
- Software-as-a-Service
- Browser-Based
- Y Combinator
website: https://usecardboard.com
---
