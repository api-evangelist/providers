---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://monkeylearn.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.medallia.com/ — a different registrable domain (monkeylearn.com -> medallia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for text analysis including sentiment analysis, keyword extraction, topic classification, and custom ML model training. Supports classifiers and extractors with Token-based authentication.
  name: MonkeyLearn API
  slug: monkeylearn-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/monkeylearn/security/monkeylearn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monkeylearn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monkeylearn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://monkeylearn.com/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/monkeylearn
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monkeylearn
- group: company
  title: ''
  type: Blog
  url: https://monkeylearn.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://monkeylearn.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monkeylearn.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/monkeylearn
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/monkeylearn/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/monkeylearn/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/monkeylearn/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: Machine learning text analysis platform with REST APIs for sentiment analysis, keyword extraction, topic classification, and custom ML model training on text data. Now part of Medallia's experience management platform.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monkeylearn.png
layout: provider
modified: '2026-06-13'
name: MonkeyLearn
nav: Providers
network: true
overview: 'MonkeyLearn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Text Analysis, Machine Learning, Sentiment Analysis, Natural Language Processing, and Text Classification.


  MonkeyLearn''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 29
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 18.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monkeylearn/monkeylearn-2026-06-20T185730.png
security:
- kind: domain-security
  name: MonkeyLearn Domain Security
  slug: monkeylearn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monkeylearn
tags:
- Text Analysis
- Machine Learning
- Sentiment Analysis
- Natural Language Processing
- Text Classification
- Keyword Extraction
- Artificial Intelligence
website: https://monkeylearn.com/
---
