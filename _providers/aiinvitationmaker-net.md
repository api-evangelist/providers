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
- description: AIInvitationMaker provides a pricing page describing credit-based plans for invitation generation.
  name: Invitation API
  slug: invitation-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aiinvitationmaker-net/plans/aiinvitationmaker-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiinvitationmaker-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aiinvitationmaker-net/llms/aiinvitationmaker-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiinvitationmaker-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiinvitationmaker-net/well-known/aiinvitationmaker-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiinvitationmaker-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiinvitationmaker-net/hosts/aiinvitationmaker-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiinvitationmaker-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiinvitationmaker-net/vendors/aiinvitationmaker-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiinvitationmaker-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiinvitationmaker.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aiinvitationmaker.net/support
- group: start
  title: ''
  type: SignUp
  url: https://aiinvitationmaker.net/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiinvitationmaker.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aiinvitationmaker.net/pricing
- group: auth
  href: https://artifacts.apis.io/aiinvitationmaker-net/security/aiinvitationmaker-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiinvitationmaker-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiinvitationmaker.net
- group: docs
  title: ''
  type: Documentation
  url: https://aiinvitationmaker.net/llms.txt
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts are published; only markdown pricing docs are available.
  evidence:
  - status: 200
    url: https://aiinvitationmaker.net/pricing.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: AIInvitationMaker.net provides an AI-powered invitation studio for weddings, birthdays, showers, graduations, parties and other events. Users can type names, dates, places and receive four editable card designs with real text, plus a private RSVP page without ads. The service offers free layout and proof list, with paid credits for AI artwork, photo blends, and print masters. Plans include Save the Date, Guest List, and Grand Ballroom with higher guest limits. The platform supports multiple languages, AI models, and integrates via an MCP server for AI assistants.
image: https://aiinvitationmaker.net/og.jpg
layout: provider
modified: '2026-12-23'
name: AIInvitationMaker.net
nav: Providers
network: true
overview: 'AIInvitationMaker.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AIInvitation, Invitation, Artificial Intelligence, RSVP, and Event.


  AIInvitationMaker.net''s developer surface includes support, signup flow, pricing, documentation, and 9 more developer resources.'
plans:
- name: AIInvitationMaker.net Plans Pricing
  plan_count: 6
  slug: aiinvitationmaker-net-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AIInvitationMaker.net Domain Security
  slug: aiinvitationmaker-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiinvitationmaker-net
tags:
- AIInvitation
- Invitation
- Artificial Intelligence
- RSVP
- Event
website: https://aiinvitationmaker.net
---
