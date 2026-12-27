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
  type: BlogRSS
  url: https://www.zest.ai/feed/
- group: auth
  href: https://artifacts.apis.io/zest-ai/security/zest-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zest-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zest.ai/
- group: company
  title: ''
  type: Blog
  url: https://zest.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zest.ai/privacy-policy
- group: other
  href: https://artifacts.apis.io/zest-ai/privacy/zest-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zest-ai-privacy-policy.yml
created: '2026-07-17'
description: Zest AI is an AI-powered lending technology company that provides credit underwriting, fraud detection, and lending intelligence software to credit unions, banks, and specialty lenders. Its machine-learning models automate credit decisioning and risk assessment, and the company reports operating over 600 active lending models in production. Zest AI operates as a B2B SaaS platform delivered to financial institutions rather than as a public developer API; no public developer portal, API documentation, OpenAPI specification, SDKs, or self-service developer surface were found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zest-ai.png
layout: provider
modified: '2026-10-06'
name: Zest AI
nav: Providers
network: true
overview: 'Zest AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lending, Credit Underwriting, Fraud Prevention, and Artificial Intelligence.


  Zest AI''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.61
      facet: regulatory
      mean: 16.6
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zest-ai/zest-ai-2026-09-02T171700.png
security:
- kind: domain-security
  name: Zest AI Domain Security
  slug: zest-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zest-ai
tags:
- Company
- Lending
- Credit Underwriting
- Fraud Prevention
- Artificial Intelligence
- Machine Learning
- Financial Services
- Fintech
website: https://zest.ai/
---
