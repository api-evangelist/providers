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
    agent_card: conformant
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/grideos-com/security/grideos-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/grideos-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/grideos-com/llms/grideos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grideos-com-llms.txt
- group: other
  href: https://artifacts.apis.io/grideos-com/a2a/grideos-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/grideos-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/grideos-com/mcp/grideos-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grideos-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/grideos-com/well-known/grideos-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grideos-com-security.txt
- group: agent
  href: https://artifacts.apis.io/grideos-com/well-known/grideos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grideos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/grideos-com/hosts/grideos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grideos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/grideos-com/vendors/grideos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grideos-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grideos.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GrideosGlobal
- group: auth
  href: https://artifacts.apis.io/grideos-com/security/grideos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grideos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grideos-com/security/grideos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grideos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grideos.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://grideos.com/mcp
  - status: 200
    url: https://grideos.com/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Grideōs builds verifiable record systems for expert work, capturing what people see, say, decide and do as the work happens, and making those records provable. The legal entity is Grideos Global Corp., a corporation registered in Alberta, Canada. It serves vehicle inspection, professional intake, and sport associations.
image: https://grideos.com/assets/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at grideos.com.
  name: Grideōs MCP Server
  slug: grideos-com-mcp-yml
modified: '2026-11-10'
name: Grideōs
nav: Providers
network: true
overview: Grideōs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Inspection, Legal, Sport, Records, and Canada.
random_paper: 33
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grideos-com/grideos-com-2026-12-08T213312.png
security:
- kind: domain-security
  name: Grideōs Domain Security
  slug: grideos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grideōs Vulnerability Disclosure
  slug: grideos-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: grideos-com
tags:
- Inspection
- Legal
- Sport
- Records
- Canada
website: https://grideos.com/
---
