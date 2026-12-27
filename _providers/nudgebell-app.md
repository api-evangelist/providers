---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent API & MCP Server provides endpoints for creating reminders via email, WhatsApp, SMS, and phone calls. Authentication uses Bearer token in Authorization header.
  name: NudgeBell Agent API
  slug: nudgebell-agent-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nudgebell-app/llms/nudgebell-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nudgebell-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/nudgebell-app/well-known/nudgebell-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nudgebell-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/nudgebell-app/hosts/nudgebell-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nudgebell-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/nudgebell-app/vendors/nudgebell-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nudgebell-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nudgebell.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nudgebell.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nudgebell.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://nudgebell.app/docs
- group: company
  title: ''
  type: Blog
  url: https://nudgebell.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://nudgebell.app/docs#mcp
- group: auth
  href: https://artifacts.apis.io/nudgebell-app/security/nudgebell-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nudgebell-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nudgebell.app/
coverage:
  checked: '2026-11-19'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec could be found.
  evidence:
  - status: 0
    url: https://api.nudgebell.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NudgeBell provides a platform for escalating reminders that can be scheduled by users or agents. It supports multiple channels such as email, WhatsApp, SMS, and phone calls, allowing customizable timing and steps. The service targets both personal use cases like birthday reminders and professional workflows for agents, offering a quick setup and integration with various communication tools. Pricing plans are available for individuals and teams, and the platform includes documentation, privacy policy, and terms of service.
image: https://nudgebell.app/og-image.png
layout: provider
modified: '2026-11-19'
name: NudgeBell
nav: Providers
network: true
overview: 'NudgeBell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reminders, Escalation, and Agents.


  NudgeBell''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NudgeBell Domain Security
  slug: nudgebell-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nudgebell-app
tags:
- Reminders
- Escalation
- Agents
website: https://nudgebell.app/
---
