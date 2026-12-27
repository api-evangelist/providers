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
api_count: 1
apis:
- description: 'REST APIs for Fraud, Enrichment, Analytics Reports, SCO Validation, and OpenEPG as documented. humanURL: https://docs.pixalate.com/apis/overview.md baseURL: https://api.pixalate.com/api/v2 openapi: op'
  name: Pixalate APIs
  slug: pixalate-apis
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pixalate/hosts/pixalate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pixalate-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixalate/vendors/pixalate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pixalate-vendors.yml
- group: build
  href: https://artifacts.apis.io/pixalate/packages/pixalate-packages.yml
  title: ''
  type: SDKs
  url: packages/pixalate-packages.yml
- group: build
  href: https://artifacts.apis.io/pixalate/packages/pixalate-packages.yml
  title: ''
  type: Packages
  url: packages/pixalate-packages.yml
- group: auth
  href: https://artifacts.apis.io/pixalate/security/pixalate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixalate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-19'
  detail: Documentation provides API details but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.pixalate.com/apis/overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Pixalate provides a market‑leading ad fraud protection, privacy, and compliance analytics platform for Connected TV, mobile apps, and websites. It offers real‑time detection of invalid traffic, child‑safety checks, and industry‑standard rankings, helping advertisers and publishers safeguard revenue and user privacy across programmatic ecosystems.
layout: provider
modified: '2026-12-19'
name: Pixalate
nav: Providers
network: true
overview: Pixalate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 16
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.2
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
    developer_ergonomics: 7.0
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
  previous_composite: 3.2
  provenance: null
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
security:
- kind: domain-security
  name: Pixalate Domain Security
  slug: pixalate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pixalate
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
