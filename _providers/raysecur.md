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
  href: https://artifacts.apis.io/raysecur/hosts/raysecur-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/raysecur-hosts.yml
- group: other
  href: https://artifacts.apis.io/raysecur/vendors/raysecur-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/raysecur-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raysecur.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raysecur.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.raysecur.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.raysecur.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.raysecur.com/blog
- group: auth
  href: https://artifacts.apis.io/raysecur/security/raysecur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raysecur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raysecur.com
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: error
    url: https://api.raysecur.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RaySecur provides advanced mail security solutions using terahertz T‑ray imaging to detect concealed threats in sealed mail and packages. Their platform offers real‑time 4D screening, analytics, and compliance tools for corporate, government, and correctional facilities, protecting privacy of legal mail and preventing contraband. RaySecur is designated by the Department of Homeland Security as a Qualified Anti‑Terrorism Technology and serves over 25 state DOCs and federal agencies.
image: https://www.raysecur.com/hubfs/RaySecur%20Logo%20-%20Stacked%20sq.png
layout: provider
modified: '2026-12-20'
name: RaySecur
nav: Providers
network: true
overview: 'RaySecur is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mail Security, Terahertz Imaging, Government, Corporate, and Compliance.


  RaySecur''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 10.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RaySecur Domain Security
  slug: raysecur-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raysecur
tags:
- Mail Security
- Terahertz Imaging
- Government
- Corporate
- Compliance
website: https://www.raysecur.com
---
