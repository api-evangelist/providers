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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rychlahypo-cz/llms/rychlahypo-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rychlahypo-cz-llms.txt
- group: build
  href: https://artifacts.apis.io/rychlahypo-cz/mcp/rychlahypo-cz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rychlahypo-cz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rychlahypo-cz/mcp/rychlahypo-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rychlahypo-cz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rychlahypo-cz/well-known/rychlahypo-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rychlahypo-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/rychlahypo-cz/hosts/rychlahypo-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rychlahypo-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/rychlahypo-cz/vendors/rychlahypo-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rychlahypo-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rychlahypo-cz/security/rychlahypo-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rychlahypo-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rychlahypo.cz/
- group: docs
  title: ''
  type: Documentation
  url: https://rychlahypo.cz/api-dokumentace
- group: docs
  title: ''
  type: APIReference
  url: https://rychlahypo.cz/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://rychlahypo.cz/metodika
- group: operate
  title: ''
  type: Contact
  url: https://rychlahypo.cz/kontakt
- group: commercial
  title: ''
  type: Pricing
  url: https://rychlahypo.cz/sazby-hypotek
created: '2026-11-24'
description: Rychlá Hypo is a Czech mortgage comparison service that aggregates offers from six major banks. It provides users with a quick calculation tool to estimate monthly payments, interest rates, and total loan costs. The platform also offers assistance with documentation and negotiation of better terms, aiming to simplify the mortgage process for consumers.
image: https://rychlahypo.cz/images/og-image.jpg?v=6
layout: provider
mcp_servers:
- description: Remote MCP server at rychlahypo.cz.
  name: Rychlá Hypo MCP Server
  slug: rychlahypo-cz-mcp-yml
modified: '2026-11-24'
name: Rychlá Hypo
nav: Providers
network: true
overview: 'Rychlá Hypo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Rychlá Hypo''s developer surface includes documentation, API reference, getting-started guide, pricing, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 7.1
    developer_ergonomics: 27.9
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Rychlá Hypo Domain Security
  slug: rychlahypo-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rychlahypo-cz
tags:
- Company
website: https://rychlahypo.cz/
---
