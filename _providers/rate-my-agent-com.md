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
- description: Public API documentation not found; site provides no machine‑readable contract.
  name: Rate-My-Agent API
  slug: rate-my-agent-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rate-my-agent-com/llms/rate-my-agent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rate-my-agent-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rate-my-agent-com/hosts/rate-my-agent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rate-my-agent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rate-my-agent-com/vendors/rate-my-agent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rate-my-agent-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.rate-my-agent.com/login
- group: auth
  href: https://artifacts.apis.io/rate-my-agent-com/security/rate-my-agent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rate-my-agent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rate-my-agent.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rate-my-agent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rate-my-agent.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.rate-my-agent.com/
- group: operate
  title: ''
  type: Support
  url: https://www.rate-my-agent.com/help
coverage:
  checked: '2026-11-23'
  detail: Docs page redirects to homepage and returns HTML with no OpenAPI or other spec links.
  evidence:
  - status: 302
    url: https://www.rate-my-agent.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rate-My-Agent is a real‑estate platform that matches home buyers and sellers with top‑rated local agents across Canada and the United States. It offers free agent matching quizzes, verified reviews, and detailed agent rankings. The service also provides mortgage, insurance, and other related resources, and donates 50% of profits to charitable causes. The site has been operating since 2005 and hosts thousands of reviews for over 20,000 agents.
layout: provider
modified: '2026-11-22'
name: Rate-My-Agent
nav: Providers
network: true
overview: 'Rate-My-Agent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Marketplace, Reviews, Agent Matching, and Mortgage.


  Rate-My-Agent''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rate-My-Agent Domain Security
  slug: rate-my-agent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rate-my-agent-com
tags:
- Real Estate
- Marketplace
- Reviews
- Agent Matching
- Mortgage
- Insurance
website: https://rate-my-agent.com/
---
