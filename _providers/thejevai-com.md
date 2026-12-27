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
api_count: 1
apis:
- description: The Jev AI API provides structured decision-making endpoints as described in the API documentation.
  name: Jev AI API
  slug: jev-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/thejevai-com/llms/thejevai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thejevai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thejevai-com/hosts/thejevai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thejevai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thejevai-com/vendors/thejevai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thejevai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thejevai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thejevai.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/thejevai-com/security/thejevai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thejevai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thejevai.com
- group: docs
  title: ''
  type: Documentation
  url: https://thejevai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://thejevai.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://thejevai.com/playground
- group: company
  title: ''
  type: Blog
  url: https://thejevai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jev-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://thejevai.com/pricing
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://thejevai.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Jev AI provides a TypeSafe AI System One model and developer platform that turns shared state into typed decisions with probabilities. It supports classification, routing, scoring, safety checks, and agent workflows via an online playground, SDKs, and a REST API. Users can define state, ask typed questions, and receive structured decision outputs with confidence scores, enabling integration into software systems for automated decision-making.
image: https://thejevai.com/og.png
layout: provider
modified: '2026-11-24'
name: Jev AI
nav: Providers
network: true
overview: 'Jev AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Decision-Making, Platform, Type Safe, and Developer Tools.


  Jev AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Jev AI Domain Security
  slug: thejevai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thejevai-com
tags:
- Artificial Intelligence
- Decision-Making
- Platform
- Type Safe
- Developer Tools
- Company
website: https://thejevai.com
---
