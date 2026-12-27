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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to the directory of youth sports, classes, and kids programs in Lodi, CA.
  name: Lodi Kids Activities API
  slug: lodi-kids-activities-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/lodikidsactivities-com/llms/lodikidsactivities-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lodikidsactivities-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lodikidsactivities-com/mcp/lodikidsactivities-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lodikidsactivities-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lodikidsactivities-com/well-known/lodikidsactivities-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lodikidsactivities-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lodikidsactivities-com/hosts/lodikidsactivities-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lodikidsactivities-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lodikidsactivities-com/vendors/lodikidsactivities-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lodikidsactivities-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lodikidsactivities.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://lodikidsactivities.com/blog
- group: auth
  href: https://artifacts.apis.io/lodikidsactivities-com/security/lodikidsactivities-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lodikidsactivities-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lodikidsactivities.com/
coverage:
  checked: '2026-11-17'
  detail: The provider's documentation is a blog with no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://lodikidsactivities.com/blog
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lodi Kids Activities provides a free directory of youth sports, classes, and kids programs in Lodi, CA. It lists soccer, swim lessons, dance, gymnastics, martial arts, summer camps and more, allowing families to compare ages, costs, and schedules to find the right fit for their children.
image: https://lodikidsactivities.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at lodikidsactivities.com.
  name: Lodi Kids Activities MCP Server
  slug: lodikidsactivities-com-mcp-yml
modified: '2026-11-17'
name: Lodi Kids Activities
nav: Providers
network: true
overview: 'Lodi Kids Activities is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Youth, Sports, Education, Community, and Directory.


  Lodi Kids Activities'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 8.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lodikidsactivities-com/lodikidsactivities-com-2026-12-08T225150.png
security:
- kind: domain-security
  name: Lodi Kids Activities Domain Security
  slug: lodikidsactivities-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lodikidsactivities-com
tags:
- Youth
- Sports
- Education
- Community
- Directory
website: https://lodikidsactivities.com/
---
