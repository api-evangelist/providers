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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/haplox/hosts/haplox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haplox-hosts.yml
- group: other
  href: https://artifacts.apis.io/haplox/vendors/haplox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haplox-vendors.yml
- group: auth
  href: https://artifacts.apis.io/haplox/security/haplox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haplox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/haplox_stock/
coverage:
  checked: '2026-12-03'
  detail: HaploX provides no public developer API and its website only lists corporate and product information without any API documentation.
  evidence:
  - status: 200
    url: https://www.haplox.com
  reason: tenant-only
  state: none
created: '2026-12-03'
description: HaploX is a privately held company that appears on secondary market platforms such as Forge Global, where shares of the company are traded. Public information about HaploX is limited, and the company does not appear to maintain a dedicated public website. The available data indicates that HaploX operates in the private equity space, offering equity to investors through marketplace listings. Further details about its products, services, or corporate structure are not publicly disclosed beyond the marketplace listings.
layout: provider
modified: '2026-12-03'
name: HaploX
nav: Providers
network: true
overview: HaploX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Marketplace, Stock Trading, and Financial Services.
random_paper: 12
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.6
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.54
  coverage:
    artifact_dirs: 6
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
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HaploX Domain Security
  slug: haplox-domain-security
  summary_line: TLSv1.3 · DMARC
slug: haplox
tags:
- Company
- Private Equity
- Marketplace
- Stock Trading
- Financial Services
website: https://forgeglobal.com/haplox_stock/
---
