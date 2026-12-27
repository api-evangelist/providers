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
  href: https://artifacts.apis.io/principal-financial/security/principal-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/principal-financial-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrincipalFinancialGroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/principalfinancialgroup
- group: company
  title: ''
  type: Website
  url: https://www.principal-financial.com
description: Principal Financial Group is a global investment management leader and the leading provider of retirement plans, insurance solutions, and asset management services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/principal-financial.png
layout: provider
modified: '2026-04-28'
name: Principal Financial Group
nav: Providers
network: true
overview: Principal Financial Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500.
press:
- date: ''
  title: Principal Financial Group uses QnABot on ...
  url: https://aws.amazon.com/blogs/machine-learning/principal-financial-group-uses-qnabot-on-aws-and-amazon-q-business-to-enhance-workforce-productivity-with-generative-ai/
- date: ''
  title: Principal Financial Group Embeds AI Across Workforce ...
  url: https://www.linkedin.com/posts/tommyloftus_the-morning-download-principal-financial-activity-7436797349580075008-NE6M
- date: ''
  title: AI is transforming the data center
  url: https://www.principalam.com/us/insights/real-estate/ai-transforming-data-center
- date: ''
  title: How Principal Financial Group fast tracked its AI plans ...
  url: https://www.ciodive.com/news/Principal-Financial-Group-generative-AI-cloud-strategy/694002/
- date: ''
  title: AI disruption and the implications for real estate
  url: https://brandassets.principal.com/m/55ca51235964976/original/Principal-Real-Estate-AI-and-Real-Estate-Series-Part-2.pdf
random_paper: 20
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.19
  coverage:
    artifact_dirs: 6
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 4.8
  previous_composite: 1.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/principal-financial/principal-financial-2026-06-20T192107.png
security:
- kind: domain-security
  name: Principal Financial Group Domain Security
  slug: principal-financial-domain-security
  summary_line: no transport/DNS hardening detected
slug: principal-financial
tags:
- Fortune 500
website: https://www.principal-financial.com
---
