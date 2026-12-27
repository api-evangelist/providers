---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/standard-gaussian/llms/standard-gaussian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/standard-gaussian-llms.txt
- group: other
  href: https://artifacts.apis.io/standard-gaussian/hosts/standard-gaussian-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/standard-gaussian-hosts.yml
- group: other
  href: https://artifacts.apis.io/standard-gaussian/vendors/standard-gaussian-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/standard-gaussian-vendors.yml
- group: auth
  href: https://artifacts.apis.io/standard-gaussian/security/standard-gaussian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standard-gaussian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standardgaussian.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://standardgaussian.com/train/privacy
- group: operate
  title: ''
  type: Support
  url: https://standardgaussian.com/train/contact
- group: company
  title: ''
  type: Blog
  url: https://standardgaussian.com/train/research
coverage:
  checked: '2026-12-23'
  detail: Standard Gaussian (Andustry, Inc.) is a services company; its llms.txt and train/catalog.json index only service, model, case-study and calculator pages, api.standardgaussian.com and docs.standardgaussian.com do not resolve, and no OpenAPI, AsyncAPI, GraphQL, MCP or other contract is published.
  evidence:
  - status: 200
    url: https://standardgaussian.com/
  - status: 200
    url: https://standardgaussian.com/llms.txt
  - status: 200
    url: https://standardgaussian.com/train/catalog.json
  - status: 200
    url: https://standardgaussian.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Standard Gaussian (operated by Andustry, Inc., backed by Y Combinator and supported by OpenAI) helps small and midsize businesses build and train their own AI models on their company data. It offers AI training and post-training (including reinforcement learning), model routing that picks a model per task to balance accuracy and cost, model evaluation, inference and deployment on the customer's servers or its own. The public site describes services and pilots; no public developer API or documentation is published.
image: https://standardgaussian.com/standard-gaussian.png
layout: provider
modified: '2026-12-23'
name: Standard Gaussian
nav: Providers
network: true
overview: 'Standard Gaussian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Model Training, Reinforcement Learning, and Model Routing.


  Standard Gaussian''s developer surface includes support, engineering blog, and 6 more developer resources.'
plans:
- name: Standard Gaussian Plans Pricing
  plan_count: 0
  slug: standard-gaussian-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Standard Gaussian Rate Limits
  slug: standard-gaussian-rate-limits
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Standard Gaussian Domain Security
  slug: standard-gaussian-domain-security
  summary_line: TLSv1.3 · HSTS
slug: standard-gaussian
tags:
- Company
- Artificial Intelligence
- Model Training
- Reinforcement Learning
- Model Routing
- Inference
- Machine Learning
website: https://standardgaussian.com/
---
