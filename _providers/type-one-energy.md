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
  href: https://artifacts.apis.io/type-one-energy/hosts/type-one-energy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/type-one-energy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/type-one-energy/security/type-one-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/type-one-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typeoneenergy.com/
- group: company
  title: ''
  type: About
  url: https://typeoneenergy.com/about/
- group: company
  title: ''
  type: Blog
  url: https://typeoneenergy.com/category/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://typeoneenergy.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://typeoneenergy.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://typeoneenergy.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://typeoneenergy.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/type-one-energy
coverage:
  checked: '2026-12-24'
  detail: Type One Energy builds fusion stellarator power plants; typeoneenergy.com is a WordPress marketing site whose nav and footer link only blog, newsroom, careers and policy pages, with no developer portal, API docs or GitHub org, and no OpenAPI, AsyncAPI, GraphQL or MCP contract on its hosts (/mcp/v1 returns the same 403 as a control path).
  evidence:
  - status: 200
    url: https://typeoneenergy.com/
  - status: 403
    url: https://typeoneenergy.com/mcp/v1
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Type One Energy is a fusion energy company developing stellarator technology, along with the industrial processes and partnerships needed for repeatable commercial deployment of fusion power plants worldwide. Describing itself as the fusion stellarator OEM, it was founded by physicists and engineers from leading stellarator research programs, is backed by investors including Breakthrough Energy Ventures and Siemens Energy Ventures, and works with partners such as the Tennessee Valley Authority on its Infinity One stellarator. The company publishes no public developer API.
image: https://typeoneenergy.com/wp-content/uploads/2026/12/Stellarator_Render_Update_16x9_fusion-reaction-view-2b.jpg
layout: provider
modified: '2026-12-24'
name: Type One Energy
nav: Providers
network: true
overview: 'Type One Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Fusion Energy, Stellarator, and Clean Energy.


  Type One Energy''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Type One Energy Domain Security
  slug: type-one-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: type-one-energy
tags:
- Company
- Energy
- Fusion Energy
- Stellarator
- Clean Energy
- Power Generation
website: https://typeoneenergy.com/
---
