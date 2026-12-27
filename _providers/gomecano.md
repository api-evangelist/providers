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
  href: https://artifacts.apis.io/gomecano/hosts/gomecano-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gomecano-hosts.yml
- group: other
  href: https://artifacts.apis.io/gomecano/vendors/gomecano-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gomecano-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gomecano/security/gomecano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gomecano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/gomecano
coverage:
  checked: '2026-12-02'
  detail: The homepage returns HTML with no machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://gomecano.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gomecano is a company identified through the API Evangelist secondary-market harvest. Public information about its services, products, or official online presence is currently limited. No verified corporate website or developer portal has been located despite attempts to access listed references. The company appears in equity market listings but lacks a dedicated API documentation site, suggesting either a nascent API offering or restricted access. Further investigation may be required to confirm any existing API endpoints or documentation.
layout: provider
modified: '2026-12-02'
name: Gomecano
nav: Providers
network: true
overview: Gomecano is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Services, and Data.
random_paper: 1
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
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
      reason: venue_as_website
  previous_composite: 1.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gomecano/gomecano-2026-12-08T212830.png
security:
- kind: domain-security
  name: Gomecano Domain Security
  slug: gomecano-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gomecano
tags:
- Company
- Technology
- Services
- Data
website: https://equityzen.com/company/gomecano
---
