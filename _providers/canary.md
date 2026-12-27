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
  href: https://artifacts.apis.io/canary/security/canary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runcanary.ai
- group: company
  title: ''
  type: Blog
  url: https://www.runcanary.ai/blog
- group: start
  title: ''
  type: Login
  url: https://www.runcanary.ai/login
- group: operate
  title: ''
  type: Support
  url: https://www.runcanary.ai/contact
created: '2026-07-17'
description: Canary is an AI QA engineer that reads your source code to understand developer intent. Push a pull request and Canary reads the diff, understands the intent, and runs feature and regression tests against your preview app across real browsers, catching broken auth flows, slow page loads, and failing checkouts before they reach production. Built by ex-Google, Windsurf, and Cognition engineers, Canary is a Y Combinator Winter 2026 company positioned as the validation layer for AI-generated code.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/canary.png
layout: provider
modified: '2026-07-18'
name: Canary
nav: Providers
network: true
overview: 'Canary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quality Assurance, Testing, Developer Tools, and Artificial Intelligence.


  Canary''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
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
screenshot: https://apis.io/screenshots/canary/canary-2026-07-25T204332.png
security:
- kind: domain-security
  name: Canary Domain Security
  slug: canary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: canary
tags:
- Company
- Quality Assurance
- Testing
- Developer Tools
- Artificial Intelligence
- Regression Testing
- DevOps
website: https://www.runcanary.ai
---
