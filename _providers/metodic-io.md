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
- description: METODIC provides a platform for planning workshops, trainings, and meetings via a web interface. Documentation is available at the public docs page.
  name: METODIC API
  slug: metodic-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/metodic-io/llms/metodic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metodic-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/metodic-io/mcp/metodic-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/metodic-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metodic-io/well-known/metodic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metodic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/metodic-io/hosts/metodic-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metodic-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/metodic-io/vendors/metodic-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metodic-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metodic.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.metodic.io/help
- group: start
  title: ''
  type: SignUp
  url: https://www.metodic.io/signup
- group: operate
  title: ''
  type: Roadmap
  url: https://www.metodic.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metodic.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metodic.io/pricing
- group: auth
  href: https://artifacts.apis.io/metodic-io/security/metodic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metodic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metodic.io/
coverage:
  checked: '2026-11-18'
  detail: The provider's documentation site serves only HTML pages with no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.metodic.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: METODIC provides a platform for planning workshops, trainings, and meetings in minutes. Users describe their session goals, and METODIC generates a complete package including timed agendas, interactive exercises, worksheets, handouts, slides, and facilitator notes. The service offers free forever credits and paid plans starting at €10/month, targeting trainers, coaches, and team leads seeking ready‑to‑run session designs.
image: https://www.metodic.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at sandbox.metodic.io.
  name: METODIC MCP Server
  slug: metodic-io-mcp-yml
modified: '2026-11-18'
name: METODIC
nav: Providers
network: true
overview: 'METODIC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workshops, Training, Meetings, and Software-as-a-Service.


  METODIC''s developer surface includes support, signup flow, pricing, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metodic-io/metodic-io-2026-12-08T230955.png
security:
- kind: domain-security
  name: METODIC Domain Security
  slug: metodic-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metodic-io
tags:
- Company
- Workshops
- Training
- Meetings
- Software-as-a-Service
- Productivity
website: https://metodic.io/
---
