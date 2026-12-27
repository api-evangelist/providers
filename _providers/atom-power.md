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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.atompower.com/
- group: company
  title: ''
  type: Blog
  url: https://www.atompower.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.atompower.com/blog-feed.xml
- group: operate
  title: ''
  type: Support
  url: https://www.atompower.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atompower.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atompower.com/terms-conditions
- group: agent
  href: https://artifacts.apis.io/atom-power/llms/atom-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atom-power-llms.txt
- group: agent
  href: https://artifacts.apis.io/atom-power/mcp/atom-power-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atom-power-mcp.yml
- group: auth
  href: https://artifacts.apis.io/atom-power/security/atom-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atom-power-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/atom-power/terms/atom-power-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atom-power-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atom-power/privacy/atom-power-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atom-power-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atom-power/eligibility/atom-power-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atom-power-eligibility.yml
coverage:
  checked: '2026-08-06'
  detail: Atom Power's "Atom Cloud" developer portal and API gateway are decommissioned — developers.atompower.com and api.atompower.com are still published as CNAMEs to Azure API Management, but both targets (apim-obsidian-prod-01.developer.azure-api.net and api-atompower.azure-api.net) return NXDOMAIN, so there is no reachable API, reference, or spec; the live Wix marketing site links no developer program at all.
  evidence:
  - note: 'DNS resolution failed: CNAME target apim-obsidian-prod-01.developer.azure-api.net returns NXDOMAIN'
    status: 0
    url: https://developers.atompower.com/apis
  - note: 'DNS resolution failed: CNAME target api-atompower.azure-api.net returns NXDOMAIN'
    status: 0
    url: https://api.atompower.com/
  - status: 400
    url: https://www.atompower.com/openapi.json
  - status: 400
    url: https://www.atompower.com/.well-known/agent-card.json
  - status: 200
    url: https://www.atompower.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Atom Power, Inc. is a Charlotte, North Carolina electrical technology company founded in 2014 that invented the Atom Switch, the world's first commercial UL-listed digital solid-state circuit breaker. The company builds SiC (silicon carbide) power modules, solid-state switchgear and panel-level Level 2 electric-vehicle charging hardware for commercial, industrial, data-center and grid-edge deployments, paired with cloud software for energy management, load balancing and charger operations. Atom Power previously ran an "Atom Cloud" developer portal on Azure API Management at developers.atompower.com with a gateway at api.atompower.com; both hostnames are now dangling CNAMEs to deleted Azure API Management instances, so no public API contract is currently reachable.
image: https://static.wixstatic.com/media/9b626a_6de3d6548956428a831983d5b6c5ef13%7Emv2.png/v1/fit/w_2500,h_1330,al_c/9b626a_6de3d6548956428a831983d5b6c5ef13%7Emv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.atompower.com over HTTP; 9 tools listed.
  name: Atom Power MCP Server
  slug: atom-power-site-mcp
modified: '2026-08-06'
name: Atom Power
nav: Providers
network: true
overview: 'Atom Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, EV Charging, Circuit Protection, and Solid State Circuit Breaker.


  Atom Power''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atom-power/atom-power-2026-08-07T161854.png
security:
- kind: domain-security
  name: Atom Power Domain Security
  slug: atom-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atom-power
tags:
- Company
- Energy
- EV Charging
- Circuit Protection
- Solid State Circuit Breaker
- Electrical Equipment
- Energy Management
- Hardware
website: https://www.atompower.com/
---
