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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/sequen-ai/security/sequen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sequen.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.sequen.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sequen.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sequen.ai/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sequen_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sequen-ai
created: '2026-07-17'
description: Sequen AI operates a Behavior Design Engine — an AI-powered ranking and real-time, in-session personalization platform for consumer applications. Its proprietary Large Event Models (LEMs) generalize user behavior from sparse event data (clicks, scrolls, hovers, purchases) to dynamically rank and re-rank product discovery, search, recommendations, and advertising with sub-20ms latency. Products include Sequen IQ (LEM-based ranking on purpose-built Sequen Ranking Clusters), Sequen Ranktune (model building and experimentation), and Sequen Rumi (analytics and behavioral-insight dashboard). The platform integrates via API with existing stacks. Sequen AI is backed by Threshold Ventures. No public developer portal, API reference, SDKs, or OpenAPI definition are published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sequen-ai.png
layout: provider
modified: '2026-07-21'
name: Sequen AI
nav: Providers
network: true
overview: 'Sequen AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Personalization, Rankings, and Recommendations.


  Sequen AI''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sequen-ai/sequen-ai-2026-09-02T154932.png
security:
- kind: domain-security
  name: Sequen AI Domain Security
  slug: sequen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sequen-ai
tags:
- Company
- Artificial Intelligence
- Personalization
- Rankings
- Recommendations
- Machine Learning
website: https://www.sequen.ai/
---
