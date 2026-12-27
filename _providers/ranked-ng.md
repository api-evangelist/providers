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
    dns_aid_index: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Ranked business directory data. Documentation reference at https://ranked.ng/api (currently not publicly accessible).
  name: Ranked API
  slug: ranked-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://ranked.ng/privacy
- group: agent
  href: https://artifacts.apis.io/ranked-ng/llms/ranked-ng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ranked-ng-llms.txt
- group: other
  href: https://artifacts.apis.io/ranked-ng/a2a/ranked-ng-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ranked-ng-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ranked-ng/mcp/ranked-ng-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ranked-ng-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ranked-ng/well-known/ranked-ng-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ranked-ng-security.txt
- group: agent
  href: https://artifacts.apis.io/ranked-ng/well-known/ranked-ng-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ranked-ng-well-known.yml
- group: other
  href: https://artifacts.apis.io/ranked-ng/hosts/ranked-ng-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ranked-ng-hosts.yml
- group: other
  href: https://artifacts.apis.io/ranked-ng/vendors/ranked-ng-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ranked-ng-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ranked.ng/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ranked.ng/privacy
- group: company
  title: ''
  type: Blog
  url: https://ranked.ng/blog
- group: auth
  href: https://artifacts.apis.io/ranked-ng/security/ranked-ng-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ranked-ng-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ranked-ng/security/ranked-ng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ranked-ng-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ranked.ng/
coverage:
  checked: '2026-11-23'
  detail: API reference page https://ranked.ng/api returns 404 and no OpenAPI or other contract is published.
  evidence:
  - status: 404
    url: https://ranked.ng/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Ranked is Nigeria's independent business visibility platform offering a directory of businesses with independent rankings computed from Google review data. It does not sell ranking positions and operates transparently under Ranked Technologies Ltd, founded May 5, 2026. The service aggregates public records and reviews to help users discover reliable business information across Nigeria.
image: https://ranked.ng/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at ranked.ng.
  name: Ranked MCP Server
  slug: ranked-ng-mcp-yml
modified: '2026-11-22'
name: Ranked
nav: Providers
network: true
overview: 'Ranked is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Directory, Nigeria, Rankings, and Data.


  Ranked''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ranked Domain Security
  slug: ranked-ng-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ranked Vulnerability Disclosure
  slug: ranked-ng-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ranked-ng
tags:
- Business
- Directory
- Nigeria
- Rankings
- Data
website: https://ranked.ng/
---
