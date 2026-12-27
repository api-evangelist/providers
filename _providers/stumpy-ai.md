---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Stumpy AI platform providing agent capabilities and integrations.
  name: Stumpy API
  slug: stumpy-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stumpy-ai/plans/stumpy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stumpy-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stumpy-ai/llms/stumpy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stumpy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/stumpy-ai/well-known/stumpy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stumpy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/stumpy-ai/hosts/stumpy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stumpy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/stumpy-ai/vendors/stumpy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stumpy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stumpy.ai/terms
- group: auth
  href: https://artifacts.apis.io/stumpy-ai/security/stumpy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stumpy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stumpy.ai/
- group: company
  title: ''
  type: Blog
  url: https://stumpy.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://stumpy.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://stumpy.ai/docs/getting-started
- group: start
  title: ''
  type: Login
  url: https://stumpy.ai/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://stumpy.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stumpy.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://stumpy.ai/sign-up
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stumpy.ai/
- group: operate
  title: ''
  type: Support
  url: https://stumpy.ai/support
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are HTML rendered without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://stumpy.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stumpy provides AI agents that automate personal and professional tasks. Their platform lets users create agents that handle messaging, scheduling, reminders, and various daily chores via a simple interface. The service emphasizes privacy, does not sell data, and does not train AI models on private conversations. Stumpy aims to reduce cognitive load by offering customizable AI assistants for email, chat, and task management.
layout: provider
modified: '2026-11-25'
name: Stumpy
nav: Providers
network: true
overview: 'Stumpy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Productivity, Privacy, and Personal Assistant.


  Stumpy''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: Stumpy Plans Pricing
  plan_count: 3
  slug: stumpy-ai-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.86
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 25.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stumpy Domain Security
  slug: stumpy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stumpy-ai
tags:
- Artificial Intelligence
- Automation
- Productivity
- Privacy
- Personal Assistant
website: https://stumpy.ai/
---
