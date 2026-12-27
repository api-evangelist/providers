---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/signalraven-ai/plans/signalraven-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signalraven-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signalraven-ai/conventions/signalraven-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signalraven-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/signalraven-ai/authentication/signalraven-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signalraven-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/signalraven-ai/llms/signalraven-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalraven-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/signalraven-ai/well-known/signalraven-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signalraven-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/signalraven-ai/hosts/signalraven-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signalraven-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalraven-ai/vendors/signalraven-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signalraven-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://signalraven.ai/integrations/webhooks
- group: start
  title: ''
  type: Login
  url: https://signalraven.ai/signin
- group: auth
  href: https://artifacts.apis.io/signalraven-ai/security/signalraven-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalraven-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signalraven.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://signalraven.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://signalraven.ai/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.signalraven.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://signalraven.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://signalraven.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://signalraven.ai/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SignalRaven-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://signalraven.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalraven.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalraven.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/signalraven-5944636/signalraven/collection/58127798-4c73256a-e776-4d53-8af6-73df749569f9
coverage:
  checked: '2026-11-24'
  detail: OpenAPI spec at https://api.signalraven.ai/openapi.json describes a Zygnal API, not SignalRaven, so no owned contract was found.
  evidence:
  - status: 200
    url: https://api.signalraven.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SignalRaven provides a platform that turns public LinkedIn engagement into actionable sales pipeline data. By monitoring LinkedIn activity around the clock, it evaluates leads through multiple qualification gates, delivering scored signals directly to tools like Slack, ChatGPT, Claude, and other integrations. Users can start a free trial without a credit card, access a Chrome extension for real‑time insights, and leverage an MCP API for custom workflows. The service emphasizes read‑only access, privacy, and no installation requirements, aiming to help revenue and SDR teams prioritize outreach efficiently.
layout: provider
modified: '2026-11-24'
name: SignalRaven
nav: Providers
network: true
overview: 'SignalRaven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Lead Generation, LinkedIn, and Automation.


  SignalRaven''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: SignalRaven Plans Pricing
  plan_count: 3
  slug: signalraven-ai-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 51.8
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SignalRaven Authentication
  slug: signalraven-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SignalRaven Domain Security
  slug: signalraven-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: signalraven-ai
tags:
- Artificial Intelligence
- Sales
- Lead Generation
- LinkedIn
- Automation
- Platform
website: https://signalraven.ai/
---
