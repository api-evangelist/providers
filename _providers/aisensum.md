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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/aisensum/security/aisensum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisensum-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aisensum/llms/aisensum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aisensum-llms.txt
- group: company
  title: ''
  type: Website
  url: https://aisensum.com
- group: operate
  title: ''
  type: Support
  url: https://aisensum.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisensum.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aisensum.com/terms-of-service/
- group: company
  title: ''
  type: Blog
  url: https://aisensum.com/ai-newsroom/
- group: commercial
  href: https://artifacts.apis.io/aisensum/terms/aisensum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aisensum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aisensum/privacy/aisensum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aisensum-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/aisensum/ai-preferences/aisensum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aisensum-ai-preferences.yml
created: '2026-07-17'
description: 'AiSensum (AISensum) builds agentic AI "teammates" that work alongside front-line staff to drive revenue, improve quality, and reduce labour while keeping the human in the lead. Operating since 2017 with a presence across Southeast Asia, it deploys purpose-built AI teammates for enterprise front-line operations in retail, F&B, hospitality and entertainment, each specialising in one measurable outcome: Daniel (revenue teammate, personalised counter offers/upsell), Sasha (time and cost teammate, bulk product-photo editing and approval), and Nicole (progress teammate, conversation scoring and cashier coaching against brand SOPs). Deployments are scoped through a half-day IFA (Intelligent Front-line Automation) Workshop. AiSensum publishes no public API, SDK, or developer portal; it is a portfolio company of 500 Global tracked in the API Evangelist network. This profile was enriched from the company''s public web presence and an on-site llms.txt.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aisensum.png
layout: provider
modified: '2026-07-17'
name: AiSensum
nav: Providers
network: true
overview: 'AiSensum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Retail, and Food and Beverage.


  AiSensum''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/aisensum/aisensum-2026-07-25T195447.png
security:
- kind: domain-security
  name: AiSensum Domain Security
  slug: aisensum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aisensum
tags:
- Company
- Artificial Intelligence
- AI Agents
- Retail
- Food and Beverage
- Hospitality
- Customer Experience
- Enterprise Software
- Southeast Asia
website: https://aisensum.com
---
