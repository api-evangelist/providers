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
  href: https://artifacts.apis.io/sidekick-data/security/sidekick-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidekick-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sidekickdata.io/
- group: company
  title: ''
  type: Blog
  url: https://www.sidekickdata.io/news/
- group: operate
  title: ''
  type: Support
  url: mailto:support@sidekickdata.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sidekickdata.io/legal-and-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sidekickdata.io/legal-and-privacy
created: '2026-07-17'
description: Sidekick is a professional AI assistant for real estate agents and brokerages, built on the same large language model technology that powers ChatGPT with custom integrations into real estate-specific data sources. From a chat-style interface it combines an agent's inputs with MLS data feeds, local market insights, and a brokerage's brand preferences to produce detailed, on-voice outputs - covering client relationship tracking, email and call interaction analysis, market trend monitoring, property comparisons, transaction document management, and compliance risk detection. Sidekick is directly integrated with MLS and association data feeds across the United States and is backed by investors including Socium Ventures, Swift Ventures, and Garuda Ventures. It is a consumer/professional SaaS product and publishes no public developer API, SDKs, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sidekick-data.png
layout: provider
modified: '2026-07-21'
name: Sidekick Data
nav: Providers
network: true
overview: 'Sidekick Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Artificial Intelligence, AI Assistant, and MLS.


  Sidekick Data''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.64
      facet: regulatory
      mean: 20.6
      score: 3.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.58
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
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sidekick-data/sidekick-data-2026-09-02T155356.png
security:
- kind: domain-security
  name: Sidekick Data Domain Security
  slug: sidekick-data-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: sidekick-data
tags:
- Company
- Real Estate
- Artificial Intelligence
- AI Assistant
- MLS
- Real Estate Agents
- Software-as-a-Service
- Brokerage
website: https://sidekickdata.io/
---
