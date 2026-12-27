---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/oper-stack-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/oper-stack-com/plans/oper-stack-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oper-stack-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/oper-stack-com/llms/oper-stack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oper-stack-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oper-stack-com/a2a/oper-stack-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oper-stack-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/oper-stack-com/hosts/oper-stack-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oper-stack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oper-stack-com/vendors/oper-stack-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oper-stack-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://oper-stack.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://oper-stack.com/guides/sales-team-onboarding-ai/
- group: auth
  href: https://artifacts.apis.io/oper-stack-com/security/oper-stack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oper-stack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oper-stack.com/
- group: company
  title: ''
  type: About
  url: https://oper-stack.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://oper-stack.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oper-stack.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oper-stack.com/terms/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite public documentation.
  evidence:
  - status: 404
    url: https://oper-stack.com/openapi.json
  - status: 404
    url: https://api.oper-stack.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OperStack is an AI visibility service created and run by Maksim Shchegolev, a solo operator managing a portfolio of 13 content brands across more than 10 countries. It offers free tools and paid products like OperStack Watch for monitoring how AI models name your business, with pricing starting at $35 per month. The platform provides site audits, AI-driven insights, and a range of SEO and visibility tools to help businesses improve their presence in AI search results.
image: https://oper-stack.com/og/og-home.png
layout: provider
modified: '2026-11-20'
name: OperStack
nav: Providers
network: true
overview: 'OperStack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Visibility, Analytics, and Solo.


  OperStack''s developer surface includes documentation, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: OperStack Plans Pricing
  plan_count: 7
  slug: oper-stack-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OperStack Domain Security
  slug: oper-stack-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oper-stack-com
tags:
- Artificial Intelligence
- SEO
- Visibility
- Analytics
- Solo
website: https://oper-stack.com/
---
