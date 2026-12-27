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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Image generation API providing access to multiple AI models via a single endpoint. Documentation at https://docs.pixfaro.com.
  name: Pixfaro Image Generation API
  slug: pixfaro-image-generation-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pixfaro-com/plans/pixfaro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixfaro-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pixfaro-com/llms/pixfaro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixfaro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixfaro-com/mcp/pixfaro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pixfaro-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pixfaro-com/well-known/pixfaro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixfaro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixfaro-com/hosts/pixfaro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixfaro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixfaro-com/vendors/pixfaro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixfaro-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pixfaro.com/status
- group: start
  title: ''
  type: Login
  url: https://api.pixfaro.com/login
- group: auth
  href: https://artifacts.apis.io/pixfaro-com/security/pixfaro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixfaro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixfaro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pixfaro.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.pixfaro.com
- group: commercial
  title: ''
  type: Pricing
  url: https://pixfaro.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://pixfaro.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixfaro.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixfaro.com/privacy
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI or other machine‑readable contract was found on the API host despite probing known paths.
  evidence:
  - status: 404
    url: https://api.pixfaro.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pixfaro provides an AI image generation service that consolidates multiple image models behind a single API endpoint and a prepaid balance system. Users can generate images, logos, stickers, and thumbnails across models like Gemini, GPT‑Image, Flux, and more, without managing individual provider accounts. The platform offers a developer portal, MCP server, and CLI, with transparent pricing per image and no subscription fees. Operated by She Just Works LLC, Pixfaro aims to simplify AI‑generated media for agents, apps, and developers.
image: https://pixfaro.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.pixfaro.com requiring OAuth.
  name: Pixfaro MCP Server
  slug: pixfaro-com-mcp-yml
modified: '2026-11-21'
name: Pixfaro
nav: Providers
network: true
overview: 'Pixfaro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, MCP, Software-as-a-Service, and Payments.


  Pixfaro''s developer surface includes documentation, API reference, pricing, support, and 12 more developer resources.'
plans:
- name: Pixfaro Plans Pricing
  plan_count: 16
  slug: pixfaro-com-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 19.5
      score: 12.1
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pixfaro Domain Security
  slug: pixfaro-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pixfaro-com
tags:
- Artificial Intelligence
- Image Generation
- MCP
- Software-as-a-Service
- Payments
website: https://pixfaro.com/
---
