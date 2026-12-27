---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
  score: 6.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ParcelLaunch Agentic Access
  operation_count: 3
  slug: parcellaunch-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: ParcelLaunch API for creating 3D flyover listings, retrieving listings and pricing.
  name: ParcelLaunch API
  slug: parcellaunch-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/parcellaunch-com/agentic-access/parcellaunch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parcellaunch-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/parcellaunch-com/plans/parcellaunch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parcellaunch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parcellaunch-com/rules/parcellaunch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/parcellaunch-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/parcellaunch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parcellaunch-com/conformance/parcellaunch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parcellaunch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parcellaunch-com/llms/parcellaunch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcellaunch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/parcellaunch-com/mcp/parcellaunch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parcellaunch-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/parcellaunch-com/hosts/parcellaunch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parcellaunch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parcellaunch-com/vendors/parcellaunch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parcellaunch-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parcellaunch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parcellaunch.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://parcellaunch.com/pricing
- group: start
  title: ''
  type: Login
  url: https://parcellaunch.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://parcellaunch.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://parcellaunch.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/parcellaunch-com/security/parcellaunch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcellaunch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcellaunch.com/
created: '2026-11-20'
description: ParcelLaunch provides 3D visualizations of property lots across the United States, allowing real estate agents and buyers to view detailed lot lines, flood zones, wetlands, contours, and nearby utilities. Users can generate branded PDFs and explore sample properties for free, with paid plans offering full access and sharing capabilities. The service is operated by The Land Mule LLC and aims to simplify land marketing without the need for drones or pilots.
image: https://parcellaunch.com/site/img/og-v2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at parcellaunch.com.
  name: ParcelLaunch MCP Server
  slug: parcellaunch-com-mcp-yml
modified: '2026-11-20'
name: ParcelLaunch
nav: Providers
network: true
overview: 'ParcelLaunch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, 3D Visualization, Property Marketing, and Software-as-a-Service.


  The ParcelLaunch catalog on APIs.io includes 1 Spectral governance ruleset.


  ParcelLaunch''s developer surface includes pricing, documentation, API reference, and 14 more developer resources.'
plans:
- name: ParcelLaunch Plans Pricing
  plan_count: 3
  slug: parcellaunch-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: ParcelLaunch API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: parcellaunch-com-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 25.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.32
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ParcelLaunch Domain Security
  slug: parcellaunch-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: parcellaunch-com-create-and-retrieve-listing
  slug: parcellaunch-com-create-and-retrieve-listing
  url: https://artifacts.apis.io/parcellaunch-com/skills/parcellaunch-com-create-and-retrieve-listing.md
slug: parcellaunch-com
tags:
- Company
- Real Estate
- 3D Visualization
- Property Marketing
- Software-as-a-Service
website: https://parcellaunch.com/
---
