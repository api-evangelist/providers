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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local businesses set up for AI agents. Search, read real prices, order/quote/book, human approves, business confirms.
  name: Entervista API
  slug: entervista-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/entervista-ai/conformance/entervista-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entervista-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entervista-ai/llms/entervista-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entervista-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/entervista-ai/hosts/entervista-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entervista-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/entervista-ai/security/entervista-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entervista-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entervista.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://entervista.ai/developers
- group: start
  title: ''
  type: Login
  url: https://entervista.ai/app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entervista.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://entervista.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entervista.ai/terms
created: '2026-11-06'
description: Entervista provides an AI‑driven platform that enables businesses to become bookable by AI assistants. Companies can teach Entervista how their services work, set real pricing, and let AI assistants find and quote open slots for customers. The system handles only exceptions, allowing owners to focus on delivery while AI manages scheduling and inquiries. This modern approach streamlines bookings and expands reach through conversational AI.
image: https://entervista.ai/site/request.png
layout: provider
modified: '2026-11-06'
name: Entervista
nav: Providers
network: true
overview: 'Entervista is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Booking, Platform, and Automation.


  Entervista''s developer surface includes support and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entervista Domain Security
  slug: entervista-ai-domain-security
  summary_line: TLSv1.3
slug: entervista-ai
tags:
- Company
- Artificial Intelligence
- Booking
- Platform
- Automation
website: https://entervista.ai/
---
