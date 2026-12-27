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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Houston provides a mission‑control platform for AI agents with connectors and MCP. Documentation is at https://ok-houston.com/docs/connectors. No public machine‑readable contract was found.
  name: Houston API
  slug: houston-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://ok-houston.com/docs/connectors
- group: start
  title: ''
  type: GettingStarted
  url: https://ok-houston.com/docs/chatgpt-mcp-setup.txt
- group: commercial
  href: https://artifacts.apis.io/ok-houston-com/plans/ok-houston-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ok-houston-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ok-houston-com/llms/ok-houston-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ok-houston-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ok-houston-com/well-known/ok-houston-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ok-houston-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ok-houston-com/hosts/ok-houston-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ok-houston-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ok-houston-com/vendors/ok-houston-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ok-houston-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ok-houston.com/news
- group: auth
  href: https://artifacts.apis.io/ok-houston-com/security/ok-houston-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ok-houston-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ok-houston.com/
- group: operate
  title: ''
  type: Support
  url: https://ok-houston.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://ok-houston.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ok-houston.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ok-houston.com/privacy
coverage:
  checked: '2026-11-19'
  detail: Documentation is provided as markdown pages without a public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://ok-houston.com/docs/connectors.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Ok Houston provides a mission‑control platform for teams working with AI agents such as ChatGPT, Claude, Gemini, Grok, and many others. It enables users to connect tools like email, calendars, APIs, CRMs, and databases into collaborative workflows that are traceable, secure, and token‑efficient. The platform offers open‑source connectors, on‑premise deployment options, fine‑grained access control, and single sign‑on via Okta. By turning conversational prompts into reusable software components, Ok Houston aims to reduce token usage by up to 98% while improving team productivity across a wide range of AI agents.
image: https://ok-houston.com/static/social-card.png?v=af711edcc77e
layout: provider
modified: '2026-11-19'
name: Ok Houston
nav: Providers
network: true
overview: 'Ok Houston is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Productivity, Integration, and Platform.


  Ok Houston''s developer surface includes documentation, getting-started guide, support, pricing, and 10 more developer resources.'
plans:
- name: Ok Houston Plans Pricing
  plan_count: 5
  slug: ok-houston-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ok Houston Domain Security
  slug: ok-houston-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ok-houston-com
tags:
- Artificial Intelligence
- Collaboration
- Productivity
- Integration
- Platform
website: https://ok-houston.com/
---
