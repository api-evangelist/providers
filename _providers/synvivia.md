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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The site-visitor Model Context Protocol server served at www.synvivia.com by the Wix hosting platform, advertised in the site's own /.well-known/api-catalog and MCP server card. It lets an agent searc
  name: SYNVIVIA Site MCP Server
  slug: synvivia-site-mcp-server
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/synvivia/well-known/synvivia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synvivia-well-known.yml
- group: other
  href: https://artifacts.apis.io/synvivia/hosts/synvivia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synvivia-hosts.yml
- group: other
  href: https://artifacts.apis.io/synvivia/vendors/synvivia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synvivia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/synvivia/security/synvivia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synvivia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synvivia.com
created: '2026-12-23'
description: Synvivia, Inc. is a Y Combinator-backed synthetic-biology company whose own site states that it "engineers molecules to reprogram cells." It conducts research funded by the National Institutes of Health, per the Financial Conflict of Interest policy published on its website. The company publishes a single-page website and no developer program, API documentation or machine-readable API contract.
layout: provider
mcp_servers:
- description: Remote MCP server at www.synvivia.com over streamable HTTP; 10 tools listed.
  name: Synvivia MCP Server
  slug: com-synvivia-www-site-mcp
modified: '2026-12-24'
name: Synvivia
nav: Providers
network: true
overview: Synvivia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Synthetic Biology, Cell Engineering, and Life Sciences.
random_paper: 9
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synvivia Domain Security
  slug: synvivia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: synvivia
tags:
- Company
- Biotechnology
- Synthetic Biology
- Cell Engineering
- Life Sciences
- Y Combinator
website: https://www.synvivia.com
---
