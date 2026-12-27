---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fitnito provides a developer portal with documentation for integrating scheduling and booking features.
  name: Fitnito API
  slug: fitnito-api
artifact_total: 4
asyncapis:
- description: ''
  name: Fitnito Com Webhooks
  slug: fitnito-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/fitnito-com/plans/fitnito-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fitnito-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fitnito-com/asyncapi/fitnito-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fitnito-com-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fitnito-com/llms/fitnito-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitnito-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fitnito-com/well-known/fitnito-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fitnito-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fitnito-com/hosts/fitnito-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitnito-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fitnito-com/vendors/fitnito-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fitnito-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.fitnito.com/members/getting-started/connect-an-ai-agent
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fitnito
- group: auth
  href: https://artifacts.apis.io/fitnito-com/security/fitnito-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitnito-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitnito.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fitnito.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://fitnito.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.fitnito.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fitnito.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fitnito.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://fitnito.com/signup
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fitnito/cursor-plugin
coverage:
  checked: '2026-11-08'
  detail: Documentation is public but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://fitnito.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fitnito provides affordable gym and studio scheduling, booking, and client management software for independent owners. Features include session scheduling, member self‑booking sites, passes, family/kids booking, optional Stripe payments, and an AI setup assistant. Free plan available with no enterprise price tag.
image: https://fitnito.com/assets/og-default-e24c2289.png
layout: provider
modified: '2026-11-08'
name: Fitnito
nav: Providers
network: true
overview: 'Fitnito is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Payments, Client Management, Fitness, and AI Assistant.


  The Fitnito catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Fitnito''s developer surface includes getting-started guide, documentation, pricing, support, signup flow, and 12 more developer resources.'
plans:
- name: Fitnito Plans Pricing
  plan_count: 3
  slug: fitnito-com-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.61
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
    developer_ergonomics: 31.9
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fitnito Domain Security
  slug: fitnito-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fitnito-com
tags:
- Scheduling
- Payments
- Client Management
- Fitness
- AI Assistant
- Small Gyms
website: https://fitnito.com/
---
