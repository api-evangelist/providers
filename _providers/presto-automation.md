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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/presto-automation/security/presto-automation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presto-automation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://presto.com/
- group: company
  title: ''
  type: Blog
  url: https://presto.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://presto.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/presto-ai
- group: company
  title: POS And Vendor Partners
  type: Partners
  url: ''
- group: other
  title: Restaurant Customers
  type: Customers
  url: ''
created: '2026-06-02'
description: Presto Automation (now operating as Presto Phoenix, Inc.) is a Silicon Valley-based voice AI and automation provider for restaurant drive-thrus and quick-service restaurant (QSR) chains. Its flagship product, Presto Voice, is an AI-driven drive-thru ordering assistant that automates order taking using in-house Natural Language Understanding (NLU) and large language models combined with automated speech recognition (ASR) and text-to-speech (TTS), with optional human-in-the-loop supervision. Presto offers a full spectrum of operating modes (supervised AI, pure AI, agent-led, and unsupervised AI) and has expanded into AI-native phone ordering for QSRs. Presto Voice integrates into existing drive-thru hardware, confirmation boards, headsets, and POS platforms through partnerships with vendors such as Oracle, PAR, and Qu, and draws on AI partnerships with OpenAI and ElevenLabs. Presto does not publish a public or partner-facing developer API, SDK, or documentation portal; integrations
  are arranged directly with the company through vendor and POS partnerships, so no API products are listed here.
features:
- description: Automated, 24/7 drive-thru order taking using in-house NLU and large language models with ASR and TTS for natural, conversational interactions.
  name: AI Drive-Thru Order Taking
- description: A full spectrum of operating modes including supervised AI, pure AI, agent-led, and unsupervised AI, where remote agents oversee or intervene as needed.
  name: Human-in-the-Loop Supervision
- description: Preference-based, time-based, and modification upselling that makes significantly more upsell attempts than human staff to increase order value.
  name: Context-Specific Upselling
- description: Support for ordering in multiple languages to serve diverse customer bases at the drive-thru.
  name: Multi-Language Ordering
- description: A proprietary system that consolidates disparate QSR menu data into a structured, centralized format with brand-level multi-location management.
  name: Menu Unification
- description: A phone ordering business unit that applies Presto's Voice AI to take orders over the phone for quick-service restaurants.
  name: AI-Native Phone Ordering
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/presto-automation.png
integrations:
- description: Leverages OpenAI GPT models to enhance the naturalness of drive-thru Voice AI conversations.
  name: OpenAI
- description: Partnership to deliver realistic, lifelike text-to-speech voices for restaurant drive-thru Voice AI.
  name: ElevenLabs
- description: Integrates with existing POS platforms, confirmation boards, drive-thru speakers, and headset systems for rapid deployment.
  name: POS And Drive-Thru Hardware
layout: provider
modified: '2026-06-03'
name: Presto Automation
nav: Providers
network: true
overview: 'Presto Automation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Voice AI, Drive-Thru, Automation, and Quick Service.


  Presto Automation''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 17.9
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/presto-automation/presto-automation-2026-06-20T192053.png
security:
- kind: domain-security
  name: Presto Automation Domain Security
  slug: presto-automation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: presto-automation
tags:
- Restaurant
- Voice AI
- Drive-Thru
- Automation
- Quick Service
- Phone Ordering
- Speech Recognition
use_cases:
- description: Offloading order taking to Voice AI to free staff for food preparation and service, saving labor hours per store per day.
  name: Drive-Thru Labor Savings
- description: Driving incremental revenue through consistent, context-aware upsell and add-on recommendations on every order.
  name: Revenue Growth Through Upselling
- description: Improving order accuracy and reducing wait times in noisy drive-thru environments.
  name: Order Accuracy And Speed
- description: Automating inbound phone orders for QSRs to reduce missed calls and staffing pressure.
  name: Phone Order Automation
website: https://presto.com/
---
