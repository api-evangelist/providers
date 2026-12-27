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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ticket buying guides and affiliate API (no public machine-readable spec)
  name: Tickets 4 Pets API
  slug: tickets-4-pets-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tickets4pets-org/llms/tickets4pets-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickets4pets-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/tickets4pets-org/mcp/tickets4pets-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tickets4pets-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/tickets4pets-org/hosts/tickets4pets-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickets4pets-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickets4pets-org/vendors/tickets4pets-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickets4pets-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickets4pets.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickets4pets.org/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://tickets4pets.org/press/
- group: docs
  title: ''
  type: Documentation
  url: https://tickets4pets.org/guides/
- group: auth
  href: https://artifacts.apis.io/tickets4pets-org/security/tickets4pets-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickets4pets-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickets4pets.org/
coverage:
  checked: '2026-11-26'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only guides are available.
  evidence:
  - status: 200
    url: https://tickets4pets.org/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tickets 4 Pets is an event-ticket affiliate website partnered with TicketNetwork via impact.com. It offers users the ability to purchase tickets for concerts, sports, and theater events, with all affiliate commissions directed to support animal shelters by providing food, blankets, medicine, and supplies. The platform aims to help shelters extend care for their animals while offering a seamless ticket-buying experience.
image: https://tickets4pets.org/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at tickets4pets.org.
  name: Tickets 4 Pets MCP Server
  slug: tickets4pets-org-mcp-yml
modified: '2026-11-26'
name: Tickets 4 Pets
nav: Providers
network: true
overview: 'Tickets 4 Pets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Ticketing, Event, Pets, Charity, and Affiliates.


  Tickets 4 Pets'' developer surface includes documentation and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tickets 4 Pets Domain Security
  slug: tickets4pets-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tickets4pets-org
tags:
- Ticketing
- Event
- Pets
- Charity
- Affiliates
website: https://tickets4pets.org/
---
