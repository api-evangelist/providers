---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    delegated_identity: false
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Yokka kanban board platform for AI coding agents
  name: Yokka API
  slug: yokka-api
artifact_total: 6
asyncapis:
- description: ''
  name: Yokka Ai Webhooks
  slug: yokka-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/yokka-ai/plans/yokka-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yokka-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yokka-ai/asyncapi/yokka-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yokka-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/yokka-ai/security/yokka-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yokka-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yokka-ai/authentication/yokka-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yokka-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/yokka-ai/llms/yokka-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yokka-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/yokka-ai/well-known/yokka-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yokka-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/yokka-ai/well-known/yokka-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yokka-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/yokka-ai/hosts/yokka-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yokka-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/yokka-ai/vendors/yokka-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yokka-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://yokka.ai/docs/api/rest/
- group: auth
  href: https://artifacts.apis.io/yokka-ai/security/yokka-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yokka-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yokka-ai/security/yokka-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yokka-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yokka.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://yokka.ai/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://yokka.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://yokka.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yokka.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yokka.ai/legal/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://yokka.ai/docs/quickstart/
coverage:
  checked: '2026-11-29'
  detail: OpenAPI endpoint https://yokka.ai/openapi.json returns an HTML SPA page instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://yokka.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Yokka provides a kanban board platform for AI coding agents, enabling teams to coordinate, monitor, and manage multiple AI-driven coding assistants. The service offers integrations with popular AI models like Claude, Codex, and ChatGPT, as well as development tools such as VS Code. Users can create boards to track agent tasks, view progress, and receive notifications when agents need attention, all while keeping code encrypted in transit and at rest. Hosted in the EU, Yokka aims to streamline AI‑assisted development workflows for individuals and organizations.
image: https://yokka.ai/og.png
layout: provider
modified: '2026-11-28'
name: Yokka
nav: Providers
network: true
overview: 'Yokka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Kanban, Collaboration, and Development.


  The Yokka catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Yokka''s developer surface includes authentication, API reference, documentation, pricing, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Yokka Plans Pricing
  plan_count: 3
  slug: yokka-ai-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 36.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Yokka Authentication
  slug: yokka-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Yokka Domain Security
  slug: yokka-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Yokka Vulnerability Disclosure
  slug: yokka-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yokka-ai
tags:
- Company
- Artificial Intelligence
- Kanban
- Collaboration
- Development
website: https://yokka.ai/
---
