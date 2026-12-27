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
  href: https://artifacts.apis.io/guggach-com/mcp/guggach-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/guggach-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/guggach-com/hosts/guggach-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guggach-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guggach.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guggach.com/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/guggach
- group: auth
  href: https://artifacts.apis.io/guggach-com/security/guggach-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guggach-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guggach.com/
coverage:
  checked: '2026-11-11'
  detail: No public API documentation or machine‑readable contract discovered; only an MCP endpoint that requires POST.
  evidence:
  - status: 405
    url: https://guggach.com/mcp
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Guggach AG operates serviced apartments in Zürich, offering fully furnished apartments for short‑term stays to business travelers, expats, and private guests. Their website highlights central location, private parking, weekly cleaning, and amenities such as a fitness room and spa. The company emphasizes convenience, quality furnishings, and a range of apartment sizes from 22 m² to 55 m², catering to project staff, expatriates, and individuals seeking temporary housing.
image: https://guggach.com/images/home-hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at guggach.com.
  name: Guggach AG MCP Server
  slug: guggach-com-mcp-yml
modified: '2026-11-10'
name: Guggach AG
nav: Providers
network: true
overview: Guggach AG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Furnished Apartments, Serviced Apartments, and Expats.
random_paper: 10
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 43.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guggach-com/guggach-com-2026-12-08T213547.png
security:
- kind: domain-security
  name: Guggach AG Domain Security
  slug: guggach-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: guggach-com
tags:
- Furnished Apartments
- Serviced Apartments
- Expats
website: https://guggach.com/
---
