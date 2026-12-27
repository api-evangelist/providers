---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'LVL Up Auto API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LVL Up Auto API
  slug: lvlupauto-com-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/lvlupauto-com/capabilities/lvlupauto-com-capability-edges.yml
  title: LVL Up Auto Business Capability Map
  type: CapabilityMap
  url: capabilities/lvlupauto-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/lvlupauto-com/rules/lvlupauto-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lvlupauto-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lvlupauto-com/vocabulary/lvlupauto-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lvlupauto-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lvlupauto-com/conformance/lvlupauto-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lvlupauto-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lvlupauto-com/llms/lvlupauto-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lvlupauto-com-llms.txt
- group: build
  href: https://artifacts.apis.io/lvlupauto-com/mcp/lvlupauto-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lvlupauto-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lvlupauto-com/mcp/lvlupauto-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lvlupauto-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lvlupauto-com/well-known/lvlupauto-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lvlupauto-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lvlupauto-com/hosts/lvlupauto-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lvlupauto-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lvlupauto-com/vendors/lvlupauto-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lvlupauto-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lvlupauto.com/news
- group: start
  title: ''
  type: Login
  url: https://lvlupauto.com/login
- group: auth
  href: https://artifacts.apis.io/lvlupauto-com/security/lvlupauto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lvlupauto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lvlupauto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lvlupauto.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://lvlupauto.com/atlas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lvlupauto.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lvlupauto.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://lvlupauto.com/api/graphql
  - status: 401
    url: https://lvlupauto.com/api/mcp
  - status: 200
    url: https://lvlupauto.com/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: LVL Up Auto provides independent dealership technology research, aggregating public signals to map vendor usage, integrations, and trends across automotive dealerships. The platform offers an Atlas of technology stacks, vendor comparisons, trend analyses, advisory guides, and field guides, updated weekly. Users can request access to detailed data and methodology, supporting informed decisions for dealer groups and technology partners.
layout: provider
mcp_servers:
- description: Remote MCP server at lvlupauto.com requiring an API key.
  name: LVL Up Auto MCP Server
  slug: lvlupauto-com-mcp-yml
modified: '2026-11-17'
name: LVL Up Auto
nav: Providers
network: true
overview: 'LVL Up Auto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dealer Technology, Vendor Scoring, Independent Research, Technology Atlas, and Dealer Group Consulting.


  The LVL Up Auto catalog on APIs.io includes 1 Spectral governance ruleset.


  LVL Up Auto''s developer surface includes documentation and 17 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: LVL Up Auto API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: lvlupauto-com-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 18.6
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lvlupauto-com/lvlupauto-com-2026-12-08T225608.png
security:
- kind: domain-security
  name: LVL Up Auto Domain Security
  slug: lvlupauto-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lvlupauto-com
tags:
- Dealer Technology
- Vendor Scoring
- Independent Research
- Technology Atlas
- Dealer Group Consulting
- Market Trends
website: https://lvlupauto.com/
---
