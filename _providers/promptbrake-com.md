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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PromptBrake provides a self‑hosted AI security testing platform with a developer portal at https://promptbrake.com/docs. The docs describe usage but no machine‑readable contract is published.
  name: PromptBrake API
  slug: promptbrake-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/promptbrake-com/plans/promptbrake-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptbrake-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/promptbrake-com/llms/promptbrake-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptbrake-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/promptbrake-com/well-known/promptbrake-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promptbrake-com-security.txt
- group: agent
  href: https://artifacts.apis.io/promptbrake-com/well-known/promptbrake-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptbrake-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptbrake-com/hosts/promptbrake-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptbrake-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptbrake-com/vendors/promptbrake-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptbrake-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptbrake.com/terms
- group: auth
  title: ''
  type: Security
  url: https://promptbrake.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptbrake.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://promptbrake.com/plans
- group: start
  title: ''
  type: Login
  url: https://promptbrake.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://promptbrake.com/docs
- group: company
  title: ''
  type: Blog
  url: https://promptbrake.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://promptbrake.com/integrations
- group: auth
  href: https://artifacts.apis.io/promptbrake-com/security/promptbrake-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/promptbrake-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/promptbrake-com/security/promptbrake-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptbrake-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptbrake.com/
coverage:
  checked: '2026-11-22'
  detail: Docs page at https://promptbrake.com/docs is a JavaScript‑rendered SPA, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://promptbrake.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PromptBrake provides automated AI security testing for chatbots, agents, and APIs. It helps developers find prompt injection, data leaks, and unsafe AI behavior before shipping. The solution is self‑hosted, offering evidence, remediation guidance, and CI release gates to ensure safe AI deployments.
image: https://promptbrake.com/static/images/og-default.png
layout: provider
modified: '2026-11-21'
name: PromptBrake
nav: Providers
network: true
overview: 'PromptBrake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Testing, Automation, and Chatbots.


  PromptBrake''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: PromptBrake Plans Pricing
  plan_count: 2
  slug: promptbrake-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 17.9
      score: 20.3
      weight: 0.15
    base: 24.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PromptBrake Domain Security
  slug: promptbrake-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PromptBrake Vulnerability Disclosure
  slug: promptbrake-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: promptbrake-com
tags:
- Artificial Intelligence
- Security
- Testing
- Automation
- Chatbots
website: https://promptbrake.com/
---
