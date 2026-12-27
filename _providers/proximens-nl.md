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
  band: agent-aware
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/proximens-nl/plans/proximens-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proximens-nl-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/proximens-nl/llms/proximens-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proximens-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/proximens-nl/mcp/proximens-nl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proximens-nl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/proximens-nl/well-known/proximens-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proximens-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/proximens-nl/hosts/proximens-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proximens-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/proximens-nl/vendors/proximens-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proximens-nl-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.proximens.nl/pricing
- group: auth
  href: https://artifacts.apis.io/proximens-nl/security/proximens-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proximens-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proximens.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://www.proximens.nl/kennisbank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proximens.nl/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proximens.nl/algemene-voorwaarden
- group: other
  title: ''
  type: CookiesPolicy
  url: https://www.proximens.nl/cookies
coverage:
  checked: '2026-11-22'
  detail: No public API documentation or machine‑readable contract discovered despite probing known hosts.
  evidence:
  - status: 200
    url: https://www.proximens.nl/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: Proximens is an AI Growth Partner based in the Netherlands, building AI‑agents, process automations and dashboards for Dutch businesses. They help companies become discoverable in Google and AI assistants like ChatGPT, Gemini and Perplexity, offering end‑to‑end solutions from initial consultation to delivery, with a focus on data safety and compliance with GDPR and the EU AI Act.
image: https://www.proximens.nl/og-mkb-ai.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.proximens.nl.
  name: Proximens MCP Server
  slug: proximens-nl-mcp-yml
modified: '2026-11-22'
name: Proximens
nav: Providers
network: true
overview: 'Proximens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Dashboards, Dutch, and Growth Partner.


  Proximens'' developer surface includes pricing, documentation, and 11 more developer resources.'
plans:
- name: Proximens Plans Pricing
  plan_count: 0
  slug: proximens-nl-plans-pricing
random_paper: 20
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proximens Domain Security
  slug: proximens-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: proximens-nl
tags:
- Artificial Intelligence
- Automation
- Dashboards
- Dutch
- Growth Partner
website: https://proximens.nl/
---
