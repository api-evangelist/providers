---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Solana token safety (rug risk score, holders, DEX data) API
  name: Strata Token Safety API
  slug: strata-token-safety-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Security
  url: https://strataagent.pythonanywhere.com/security
- group: company
  title: ''
  type: Blog
  url: https://blog.pythonanywhere.com/
- group: commercial
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/plans/strataagent-pythonanywhere-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strataagent-pythonanywhere-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/conformance/strataagent-pythonanywhere-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strataagent-pythonanywhere-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/llms/strataagent-pythonanywhere-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strataagent-pythonanywhere-com-llms.txt
- group: other
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/a2a/strataagent-pythonanywhere-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/strataagent-pythonanywhere-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/well-known/strataagent-pythonanywhere-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strataagent-pythonanywhere-com-security.txt
- group: agent
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/well-known/strataagent-pythonanywhere-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strataagent-pythonanywhere-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/hosts/strataagent-pythonanywhere-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strataagent-pythonanywhere-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pythonanywhere.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.pythonanywhere.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pythonanywhere.com/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.pythonanywhere.com/pages/DjangoStaticFiles
- group: auth
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/authentication/strataagent-pythonanywhere-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strataagent-pythonanywhere-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/security/strataagent-pythonanywhere-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strataagent-pythonanywhere-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strataagent-pythonanywhere-com/security/strataagent-pythonanywhere-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strataagent-pythonanywhere-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strataagent.pythonanywhere.com
- group: docs
  title: ''
  type: Documentation
  url: https://strataagent.pythonanywhere.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://strataagent.pythonanywhere.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://strataagent.pythonanywhere.com/get-key
- group: commercial
  title: ''
  type: Pricing
  url: https://strataagent.pythonanywhere.com/pricing
created: '2026-12-10'
description: Strata provides free and paid Solana token safety and readability APIs. It offers endpoints to assess token authority, holder concentration, risk scores, market data, wallet portfolios, trending tokens, and text readability analysis. Users can obtain a safety badge SVG and use batch checks, with 500 free calls per IP per day and optional API keys for higher limits.
layout: provider
modified: '2026-12-10'
name: Strata
nav: Providers
network: true
overview: 'Strata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solana, Token Safety, and Readability.


  Strata''s developer surface includes engineering blog, support, getting-started guide, authentication, documentation, pricing, signup flow, and 14 more developer resources.'
plans:
- name: Strata Plans Pricing
  plan_count: 9
  slug: strataagent-pythonanywhere-com-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 29.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Strata Authentication
  slug: strataagent-pythonanywhere-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Strata Domain Security
  slug: strataagent-pythonanywhere-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Strata Vulnerability Disclosure
  slug: strataagent-pythonanywhere-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: strataagent-pythonanywhere-com
tags:
- Company
- Solana
- Token Safety
- Readability
website: https://strataagent.pythonanywhere.com
---
