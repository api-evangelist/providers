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
  href: https://artifacts.apis.io/ranker/security/ranker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ranker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ranker.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ranker.com/terms
- group: commercial
  href: https://artifacts.apis.io/ranker/terms/ranker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ranker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ranker/eligibility/ranker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ranker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ranker/ai-preferences/ranker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ranker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ranker/data-license/ranker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ranker-data-license.yml
created: '2026-07-17'
description: Ranker is a consumer internet company that runs ranker.com, a crowdsourced ranking and voting platform where users vote on and create rankings across pop culture, entertainment, film, TV, music, food, sports, and other consumer topics. Its business arm licenses "Ranker Insights" audience-intelligence and opinion-graph data - drawn from more than 1.5 billion votes, 115 million voters, and 260,000 rankings - to brands, agencies, publishers, and for AI/LLM training. Ranker does not publish a public, self-serve developer API; a private api.ranker.com powers the site and its robots.txt prohibits automated scraping and AI/LLM training use. Data access is sales-led via business.ranker.com. Backed by Bullpen Capital and DCVC.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ranker.png
layout: provider
modified: '2026-07-20'
name: Ranker
nav: Providers
network: true
overview: Ranker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Entertainment, Media, and Rankings.
random_paper: 3
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ranker/ranker-2026-10-11T113122.png
security:
- kind: domain-security
  name: Ranker Domain Security
  slug: ranker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ranker
tags:
- Company
- Consumer
- Entertainment
- Media
- Rankings
- Audience Intelligence
- Data Licensing
- Market Research
website: https://www.ranker.com
---
