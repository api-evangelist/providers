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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tkawen-com/llms/tkawen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tkawen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tkawen-com/a2a/tkawen-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tkawen-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tkawen-com/mcp/tkawen-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tkawen-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tkawen-com/well-known/tkawen-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tkawen-com-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/tkawen-com/well-known/tkawen-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tkawen-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/tkawen-com/well-known/tkawen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tkawen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tkawen-com/hosts/tkawen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tkawen-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tkawen.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tkawen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tkawen.com/privacy
- group: start
  title: ''
  type: Login
  url: https://tkawen.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tkawen
- group: company
  title: ''
  type: Blog
  url: https://tkawen.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tkawen.com/getting-started/
- group: auth
  href: https://artifacts.apis.io/tkawen-com/security/tkawen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tkawen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tkawen.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tkawen.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tkawen.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages return HTML shells and no machine‑readable OpenAPI spec could be fetched.
  evidence:
  - status: 200
    url: https://docs.tkawen.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TKAWEN is an Algerian digital startup delivering an integrated ecosystem for digital formation, documentation, virtual conferences, e‑commerce, and artificial intelligence. Their product suite includes Mystoq, LIQAA, AlgeriaCertify, TKAWEN Academy, PharmaPro, AmbulanceDZ, and TKAWEN Voice, all aimed at modernizing digital services across education, certification, commerce, and AI-driven solutions.
image: https://tkawen.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at tkawen.com.
  name: TKAWEN MCP Server
  slug: tkawen-com-mcp-yml
modified: '2026-11-26'
name: TKAWEN
nav: Providers
network: true
overview: 'TKAWEN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital, Startups, Algeria, and Artificial Intelligence.


  TKAWEN''s developer surface includes engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 22.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - algeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TKAWEN Domain Security
  slug: tkawen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tkawen-com
tags:
- Company
- Digital
- Startups
- Algeria
- Artificial Intelligence
website: https://tkawen.com/
---
