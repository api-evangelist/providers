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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gigstamp-co-uk/llms/gigstamp-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigstamp-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/gigstamp-co-uk/mcp/gigstamp-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gigstamp-co-uk-mcp.yml
- group: other
  href: https://artifacts.apis.io/gigstamp-co-uk/hosts/gigstamp-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigstamp-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/gigstamp-co-uk/vendors/gigstamp-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigstamp-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gigstamp-co-uk/security/gigstamp-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigstamp-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigstamp.co.uk/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.gigstamp.co.uk/api/mcp
  - status: 403
    url: https://gigstamp.co.uk/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Gigstamp provides free gig listings for a growing set of UK cities, covering grassroots shows at independent venues to major concerts. The platform offers searchable city guides, ticket links, and up‑to‑date event information, helping music fans discover live performances across Oxford, Brighton, Sheffield, Leeds and many more locations.
layout: provider
mcp_servers:
- description: Remote MCP server at www.gigstamp.co.uk.
  name: gigstamp MCP Server
  slug: gigstamp-co-uk-mcp-yml
modified: '2026-11-10'
name: gigstamp
nav: Providers
network: true
overview: gigstamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Event, United Kingdom, Listings, and Community.
random_paper: 24
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigstamp-co-uk/gigstamp-co-uk-2026-12-08T212347.png
security:
- kind: domain-security
  name: gigstamp Domain Security
  slug: gigstamp-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gigstamp-co-uk
tags:
- Music
- Event
- United Kingdom
- Listings
- Community
- Company
website: https://gigstamp.co.uk/
---
