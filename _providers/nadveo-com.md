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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nadveo provides an online booking, order management, team coordination, and payment platform for service‑based businesses.
  name: Nadveo API
  slug: nadveo-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nadveo-com/llms/nadveo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nadveo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nadveo-com/mcp/nadveo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nadveo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nadveo-com/well-known/nadveo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nadveo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nadveo-com/hosts/nadveo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nadveo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nadveo-com/vendors/nadveo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nadveo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nadveo-com/security/nadveo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nadveo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nadveo.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://nadveo.com/signup?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nadveo.com/terms?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nadveo.com/privacy?lang=en
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://nadveo.com/openapi.json
  - status: 404
    url: https://api.nadveo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nadveo provides an online booking, order management, team coordination, and payment platform for service‑based businesses. It supports multiple industries such as air‑conditioning, electrical, plumbing, cleaning, pest‑control and pool‑solar services. Users can create customizable service templates, accept bookings 24/7, track jobs, manage technicians, and process payments, all through a web‑based interface without installing separate apps. The platform emphasizes automation, real‑time scheduling, and integrated financial reporting, aiming to streamline operations for small and medium enterprises.
layout: provider
mcp_servers:
- description: Remote MCP server at nadveo.com.
  name: Nadveo MCP Server
  slug: nadveo-com-mcp-yml
modified: '2026-11-19'
name: Nadveo
nav: Providers
network: true
overview: 'Nadveo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Booking, Service Management, Payments, and Small Business.


  Nadveo''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: first-party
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
  name: Nadveo Domain Security
  slug: nadveo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nadveo-com
tags:
- Software-as-a-Service
- Booking
- Service Management
- Payments
- Small Business
website: https://nadveo.com/
---
