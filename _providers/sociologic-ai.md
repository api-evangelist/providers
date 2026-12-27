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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at SocioLogic developer docs.
  name: SocioLogic API
  slug: sociologic-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sociologic-ai/plans/sociologic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sociologic-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sociologic-ai/llms/sociologic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sociologic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sociologic-ai/well-known/sociologic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sociologic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sociologic-ai/hosts/sociologic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sociologic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sociologic-ai/vendors/sociologic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sociologic-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.sociologic.ai/login
- group: auth
  href: https://artifacts.apis.io/sociologic-ai/security/sociologic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sociologic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sociologic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sociologic.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.sociologic.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sociologic.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sociologic.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sociologic.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sociologic.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sociologic.ai/terms
- group: agent
  title: ''
  type: llms.txt
  url: https://www.sociologic.ai/llms.txt
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are HTML/JS without a published OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://www.sociologic.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SocioLogic provides an AI agent infrastructure platform that lets developers discover, install, and run verified agents via a single CLI. The service offers unified API access, autonomous per‑request payments, edge‑deployed latency under 50 ms, and unified billing with audit trails. It targets developers who need multi‑capability agents without managing separate integrations or authentication tokens.
layout: provider
modified: '2026-11-24'
name: SocioLogic
nav: Providers
network: true
overview: 'SocioLogic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Infrastructure, CLI, Autonomous Payments, and Developer Tools.


  SocioLogic''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: SocioLogic Plans Pricing
  plan_count: 4
  slug: sociologic-ai-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 25.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SocioLogic Domain Security
  slug: sociologic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sociologic-ai
tags:
- AI Agents
- Infrastructure
- CLI
- Autonomous Payments
- Developer Tools
website: https://sociologic.ai/
---
