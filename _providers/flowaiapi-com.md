---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Managed inference API for AI agents.
  name: Flow AI API
  slug: flow-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flowaiapi-com/plans/flowaiapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowaiapi-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flowaiapi-com/changelog/flowaiapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flowaiapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/flowaiapi-com/conformance/flowaiapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowaiapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowaiapi-com/llms/flowaiapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowaiapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/flowaiapi-com/hosts/flowaiapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowaiapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowaiapi-com/vendors/flowaiapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowaiapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowaiapi.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://flowaiapi.com/status
- group: auth
  title: ''
  type: Security
  url: https://flowaiapi.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://flowaiapi.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowaiapi.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://flowaiapi.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowaiapi
- group: auth
  href: https://artifacts.apis.io/flowaiapi-com/security/flowaiapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowaiapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowaiapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flowaiapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flowaiapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://flowaiapi.com/docs#quickstart
- group: company
  title: ''
  type: Blog
  url: https://flowaiapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flowaiapi.com/pricing
- group: other
  title: ''
  type: Solutions
  url: https://flowaiapi.com/solutions
created: '2026-11-08'
description: Flow AI provides managed inference for AI agents, routing each request to the cheapest compatible model (OpenAI or Anthropic) that can complete the task. It offers a subscription with a free trial and transparent pricing, handling model selection, cost optimization, and token usage, enabling developers to integrate powerful AI capabilities without managing multiple provider APIs directly.
image: https://flowaiapi.com/opengraph-image?f15fc246e2c83d9b
layout: provider
modified: '2026-11-08'
name: Flow AI
nav: Providers
network: true
overview: 'Flow AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Inference, Managed, OpenAI, and Anthropic.


  Flow AI''s developer surface includes changelog, sandbox, documentation, API reference, getting-started guide, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Flow AI Plans Pricing
  plan_count: 2
  slug: flowaiapi-com-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowaiapi-com/flowaiapi-com-2026-12-08T210038.png
security:
- kind: domain-security
  name: Flow AI Domain Security
  slug: flowaiapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flowaiapi-com
tags:
- Artificial Intelligence
- Inference
- Managed
- OpenAI
- Anthropic
website: https://flowaiapi.com/
---
