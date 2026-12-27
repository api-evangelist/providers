---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server for managing pantry inventory, recipes, meal plans, and shopping lists via AI assistants.
  name: Pantry Persona MCP
  slug: pantry-persona-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/pantrypersona-com/plans/pantrypersona-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pantrypersona-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/pantrypersona-com/authentication/pantrypersona-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pantrypersona-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pantrypersona-com/llms/pantrypersona-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pantrypersona-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pantrypersona-com/mcp/pantrypersona-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pantrypersona-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pantrypersona-com/mcp/pantrypersona-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pantrypersona-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pantrypersona-com/well-known/pantrypersona-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pantrypersona-com-security.txt
- group: auth
  href: https://artifacts.apis.io/pantrypersona-com/well-known/pantrypersona-com-pantrypersona-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pantrypersona-com-pantrypersona-security.txt
- group: agent
  href: https://artifacts.apis.io/pantrypersona-com/well-known/pantrypersona-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pantrypersona-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pantrypersona-com/hosts/pantrypersona-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pantrypersona-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pantrypersona-com/vendors/pantrypersona-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pantrypersona-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pantrypersona.com/security
- group: start
  title: ''
  type: Login
  url: https://www.pantrypersona.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pantrypersona.com/setup/developer
- group: auth
  href: https://artifacts.apis.io/pantrypersona-com/security/pantrypersona-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pantrypersona-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pantrypersona-com/security/pantrypersona-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantrypersona-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pantrypersona.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pantrypersona.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.pantrypersona.com/docs/mcp-integration
- group: docs
  title: ''
  type: APIReference
  url: https://www.pantrypersona.com/docs/mcp-integration
- group: company
  title: ''
  type: Blog
  url: https://www.pantrypersona.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pantrypersona.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pantrypersona.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pantrypersona.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.pantrypersona.com/faq
created: '2026-11-20'
description: Pantry Persona provides an AI‑integrated pantry management service that tracks ingredients, recipes, meal plans, and shopping lists across conversational AI platforms like ChatGPT, Claude, Muse, and Gemini Spark. Users can share pantry data with partners, access free core features forever, and upgrade to a Pro plan for advanced nutrition insights and multi‑user support. The platform emphasizes reducing food waste and simplifying kitchen organization through seamless AI plugins and web interfaces.
image: https://www.pantrypersona.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.pantrypersona.com requiring an API key.
  name: Pantry Persona MCP Server
  slug: pantrypersona-com-mcp-yml
modified: '2026-11-20'
name: Pantry Persona
nav: Providers
network: true
overview: 'Pantry Persona is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Kitchen, Pantry, and Meal Planning.


  Pantry Persona''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Pantry Persona Plans Pricing
  plan_count: 3
  slug: pantrypersona-com-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 32.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pantry Persona Authentication
  slug: pantrypersona-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pantry Persona Domain Security
  slug: pantrypersona-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pantry Persona Vulnerability Disclosure
  slug: pantrypersona-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pantrypersona-com
tags:
- Company
- Artificial Intelligence
- Kitchen
- Pantry
- Meal Planning
- Software-as-a-Service
website: https://www.pantrypersona.com/
---
