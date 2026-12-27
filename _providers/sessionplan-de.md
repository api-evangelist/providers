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
- description: Sessionplan mentions an API for snapshot encoding/decoding but no public documentation or machine‑readable contract is available.
  name: Sessionplan API
  slug: sessionplan-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/sessionplan-de/llms/sessionplan-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sessionplan-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/sessionplan-de/mcp/sessionplan-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sessionplan-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/sessionplan-de/hosts/sessionplan-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sessionplan-de-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://sessionplan.de/blog
- group: auth
  href: https://artifacts.apis.io/sessionplan-de/security/sessionplan-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sessionplan-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sessionplan.de/
- group: docs
  title: ''
  type: APIReference
  url: https://sessionplan.de/data/openapi.yaml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sessionplan.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sessionplan.de/impressum
coverage:
  checked: '2026-11-24'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files were found despite the site mentioning an API.
  evidence:
  - status: 404
    url: https://sessionplan.de/openapi.json
  - status: 404
    url: https://sessionplan.de/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sessionplan is a free, open‑source web tool that lets solo trainers, workshop organizers and small teams plan and visualise session agendas using a drag‑and‑drop timeline. All data is stored locally in the browser or optionally encrypted and saved via a dynamic link, ensuring privacy by design. The service runs on servers located in Germany, offers no commercial motives, and provides templates, enterprise features and an API for snapshot encoding/decoding.
image: https://sessionplan.de/assets/preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at sessionplan.de.
  name: Sessionplan MCP Server
  slug: sessionplan-de-mcp-yml
modified: '2026-11-24'
name: Sessionplan
nav: Providers
network: true
overview: 'Sessionplan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Workshop Planning, Drag And Drop, Open Source, and Training Tools.


  Sessionplan''s developer surface includes engineering blog, API reference, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sessionplan Domain Security
  slug: sessionplan-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sessionplan-de
tags:
- Workshop Planning
- Drag And Drop
- Open Source
- Training Tools
website: https://sessionplan.de/
---
