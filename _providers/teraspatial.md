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
  href: https://artifacts.apis.io/teraspatial/hosts/teraspatial-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teraspatial-hosts.yml
- group: other
  href: https://artifacts.apis.io/teraspatial/vendors/teraspatial-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teraspatial-vendors.yml
- group: auth
  href: https://artifacts.apis.io/teraspatial/security/teraspatial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teraspatial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/company/teraspatial/
coverage:
  checked: '2026-12-23'
  detail: Root URL returns HTML shell with no OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.teraspatial.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TeraSpatial is a pre-IPO company listed on Nasdaq Private Market, offering investors the opportunity to buy or invest in its stock before it goes public. The company focuses on spatial data solutions, providing advanced geospatial analytics and services to enterprise clients. While detailed public information is limited, the Nasdaq listing includes consent management notices and regulatory disclosures, indicating compliance with data protection standards. TeraSpatial aims to leverage cutting‑edge location‑based technologies to enable smarter decision‑making across industries such as logistics, agriculture, and urban planning.
layout: provider
modified: '2026-12-23'
name: TeraSpatial
nav: Providers
network: true
overview: TeraSpatial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 18
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.8
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TeraSpatial Domain Security
  slug: teraspatial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teraspatial
tags:
- Company
website: https://www.nasdaqprivatemarket.com/company/teraspatial/
---
