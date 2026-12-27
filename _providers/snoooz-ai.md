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
  band: agent-ready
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Snoooz Ai Webhooks
  slug: snoooz-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/snoooz-ai/plans/snoooz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snoooz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snoooz-ai/asyncapi/snoooz-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/snoooz-ai-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://snoooz.ai/security
- group: agent
  href: https://artifacts.apis.io/snoooz-ai/llms/snoooz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snoooz-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/snoooz-ai/well-known/snoooz-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snoooz-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/snoooz-ai/well-known/snoooz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snoooz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/snoooz-ai/hosts/snoooz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snoooz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/snoooz-ai/vendors/snoooz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snoooz-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snoooz.ai/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.snoooz.ai
- group: auth
  title: ''
  type: Security
  url: https://snoooz.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snoooz.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://snoooz.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://snoooz.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.snoooz.ai/help/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snoooz.ai/
- group: auth
  href: https://artifacts.apis.io/snoooz-ai/security/snoooz-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snoooz-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/snoooz-ai/security/snoooz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snoooz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snoooz.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.snoooz.ai/mcp
  - status: 403
    url: https://snoooz.ai/mcp
  - status: 200
    url: https://snoooz.ai/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Snoooz AI provides an AI‑powered email automation platform for teams and shared inboxes. It drafts, sends, routes, labels, escalates, and follows up on messages across Gmail, Outlook and other business email services, helping reduce manual handling and improve response times. The service includes customizable workflows, integration with help‑desk knowledge bases, and a demo booking option for enterprises.
layout: provider
modified: '2026-11-24'
name: Snoooz AI
nav: Providers
network: true
overview: 'Snoooz AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Email Automation, Team Collaboration, Software-as-a-Service, and Productivity.


  The Snoooz AI catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Snoooz AI''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Snoooz AI Plans Pricing
  plan_count: 4
  slug: snoooz-ai-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 36.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snoooz AI Domain Security
  slug: snoooz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Snoooz AI Trust Center
  slug: snoooz-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: snoooz-ai
tags:
- Artificial Intelligence
- Email Automation
- Team Collaboration
- Software-as-a-Service
- Productivity
website: https://snoooz.ai/
---
