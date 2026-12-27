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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TimelinesAI as documented at https://timelines.ai/docs
  name: TimelinesAI API
  slug: timelinesai-api
artifact_total: 5
asyncapis:
- description: ''
  name: Timelines Ai Webhooks
  slug: timelines-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/timelines-ai/plans/timelines-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timelines-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/timelines-ai/asyncapi/timelines-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/timelines-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/timelines-ai/authentication/timelines-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timelines-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/timelines-ai/llms/timelines-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timelines-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/timelines-ai/well-known/timelines-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/timelines-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/timelines-ai/well-known/timelines-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timelines-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/timelines-ai/hosts/timelines-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timelines-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/timelines-ai/vendors/timelines-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timelines-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timelines.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.timelines.ai/en
- group: operate
  title: ''
  type: Roadmap
  url: https://timelines.ai/academy/whatsapp-mcp/roadmap-and-forecast/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timelines.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://timelines.ai/pricing-pipedrive-integration
- group: start
  title: ''
  type: Login
  url: https://app.timelines.ai/accounts/login
- group: company
  title: ''
  type: Blog
  url: https://timelines.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://timelines.ai/whatsapp-mcp/docs/claude
- group: docs
  title: ''
  type: Documentation
  url: https://help.timelines.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.timelines.ai\
- group: auth
  href: https://artifacts.apis.io/timelines-ai/security/timelines-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timelines-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timelines.ai/
created: '2026-11-26'
description: TimelinesAI provides a platform that connects WhatsApp messaging and calls to customer‑relationship‑management (CRM) systems. It offers shared inboxes, multiple‑number management, mass messaging, call recording with transcription, and AI‑driven workflow automation for businesses and teams that need to handle WhatsApp communications within their existing sales and support tools.
image: https://timelines.ai/images/og-default.png
layout: provider
modified: '2026-11-26'
name: TimelinesAI
nav: Providers
network: true
overview: 'TimelinesAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include WhatsApp, CRM Integration, Shared Inbox, Call Recording, and AI Automation.


  The TimelinesAI catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TimelinesAI''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: TimelinesAI Plans Pricing
  plan_count: 3
  slug: timelines-ai-plans-pricing
random_paper: 17
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 41.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TimelinesAI Authentication
  slug: timelines-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TimelinesAI Domain Security
  slug: timelines-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: timelines-ai
tags:
- WhatsApp
- CRM Integration
- Shared Inbox
- Call Recording
- AI Automation
- Mass Messaging
- Sales Tools
website: https://timelines.ai/
---
