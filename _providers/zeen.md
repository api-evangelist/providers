---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    agent_skills: verified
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/zeen/security/zeen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeen.com
- group: start
  title: ''
  type: SignUp
  url: https://zeen.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeen.com/terms
- group: agent
  href: https://artifacts.apis.io/zeen/llms/zeen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeen-llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://zeen.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Zeen is an AI-powered autonomous personal finance platform — a money copilot that connects to your financial accounts and uses background AI agents to manage money on your behalf. Its features include an interactive AI financial copilot that answers questions in real time, Guard (loss prevention that avoids overdraft fees and cancels unused subscriptions), Grow (yield optimization that moves idle balances to higher-interest accounts), and Guide (spending insights). As of mid-2026 Zeen is in pre-launch with a public waitlist. Zeen is backed by Cowboy Ventures and is tracked in the API Evangelist network as a company profile.
image: https://zeen.com/favicon/favicon.svg
layout: provider
modified: '2026-07-21'
name: Zeen
nav: Providers
network: true
overview: 'Zeen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Personal Finance, and Artificial Intelligence.


  Zeen''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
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
screenshot: https://apis.io/screenshots/zeen/zeen-2026-10-11T194227.png
security:
- kind: domain-security
  name: Zeen Domain Security
  slug: zeen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zeen
tags:
- Company
- Financial Services
- Fintech
- Personal Finance
- Artificial Intelligence
- AI Agents
- Autonomous Finance
- Consumer
website: https://zeen.com
---
