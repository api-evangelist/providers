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
- group: company
  title: ''
  type: Website
  url: https://housewhisper.ai
- group: company
  title: ''
  type: About
  url: https://housewhisper.ai/about
- group: company
  title: ''
  type: Blog
  url: https://housewhisper.ai/in-the-news
- group: start
  title: ''
  type: SignUp
  url: https://housewhisper.ai/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://dashboard.housewhisper.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:support@housewhisper.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://housewhisper.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://housewhisper.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/housewhisper/llms/housewhisper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/housewhisper-llms.txt
- group: auth
  href: https://artifacts.apis.io/housewhisper/security/housewhisper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/housewhisper-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/housewhisper/terms/housewhisper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/housewhisper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/housewhisper/privacy/housewhisper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/housewhisper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/housewhisper/eligibility/housewhisper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/housewhisper-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/housewhisper/data-license/housewhisper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/housewhisper-data-license.yml
created: '2026-07-17'
description: 'HouseWhisper (legal name Real Estate Productivity, Inc.) is a Seattle-based AI platform for real estate teams and brokerages, founded by former Zillow executives. It acts as a 24/7 AI teammate that automates the full lead lifecycle through personalized voice and text conversations: a Lead Engine that re-engages and revives cold database contacts, a Rules Engine that routes leads to the right agent with fallback escalations, and an AI Teammate that handles CRM updates, follow-ups, scheduling, reminders, and administrative busywork by call or text. It connects to real estate CRM, dialer, and calendar systems via API keys with no data migration, integrating with Follow Up Boss, Sierra Interactive, kvCORE, MoxiWorks, Salesforce, Lofty, HubSpot, and others. Pricing is outcome-based (a small monthly platform fee plus referral fees on closed deals). HouseWhisper has raised roughly $10M in seed funding led by Mayfield. The company does not currently publish a public developer API,
  documentation, or SDKs.'
image: https://www.housewhisper.ai/og-image.png
layout: provider
modified: '2026-07-19'
name: Housewhisper
nav: Providers
network: true
overview: 'Housewhisper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Artificial Intelligence, AI Assistant, and Voice AI.


  Housewhisper''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/housewhisper/housewhisper-2026-07-25T221529.png
security:
- kind: domain-security
  name: Housewhisper Domain Security
  slug: housewhisper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: housewhisper
tags:
- Company
- Real Estate
- Artificial Intelligence
- AI Assistant
- Voice AI
- Lead Management
- CRM
- PropTech
- Sales Automation
website: https://housewhisper.ai
---
