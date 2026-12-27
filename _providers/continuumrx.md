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
  href: https://artifacts.apis.io/continuumrx/hosts/continuumrx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/continuumrx-hosts.yml
- group: other
  href: https://artifacts.apis.io/continuumrx/vendors/continuumrx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/continuumrx-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://continuumrx.com/blog/
- group: auth
  href: https://artifacts.apis.io/continuumrx/security/continuumrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/continuumrx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://continuumrx.com/
coverage:
  checked: '2026-10-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec found on api.continuumrx.com despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.continuumrx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: ContinuumRx provides home and site-based infusion therapies and services, partnering with healthcare systems to improve post-acute care coordination, patient outcomes, and financial performance. With over twenty years of experience, they offer antibiotic, enteral, parenteral, IVIG, heart‑failure, and biologic therapies, along with patient education and referral resources.
layout: provider
modified: '2026-10-10'
name: ContinuumRx
nav: Providers
network: true
overview: 'ContinuumRx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Infusion Therapy, Home Care, and Post-Acute.


  ContinuumRx''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/continuumrx/continuumrx-2026-11-03T125214.png
security:
- kind: domain-security
  name: ContinuumRx Domain Security
  slug: continuumrx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: continuumrx
tags:
- Company
- Healthcare
- Infusion Therapy
- Home Care
- Post-Acute
website: https://continuumrx.com/
---
