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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Micronotes Agentic Access
  operation_count: 15
  slug: micronotes-agentic-access
  summary_line: 15 operations · 12 acting
api_count: 1
apis:
- baseURL: https://eligen.io
  baseurl_source: declared
  description: Micronotes API providing marketing engine endpoints
  name: Micronotes API
  slug: micronotes-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/micronotes/agentic-access/micronotes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/micronotes-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/micronotes/rules/micronotes-rules.yml
  title: ''
  type: Spectral
  url: rules/micronotes-rules.yml
- group: auth
  href: https://artifacts.apis.io/micronotes/security/micronotes-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/micronotes-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/micronotes/errors/micronotes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/micronotes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/micronotes/conformance/micronotes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/micronotes-conformance.yml
- group: build
  href: https://artifacts.apis.io/micronotes/mcp/micronotes-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/micronotes-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/micronotes/mcp/micronotes-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/micronotes-mcp.yml
- group: auth
  href: https://artifacts.apis.io/micronotes/well-known/micronotes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/micronotes-security.txt
- group: auth
  href: https://artifacts.apis.io/micronotes/well-known/micronotes-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/micronotes-app-security.txt
- group: agent
  href: https://artifacts.apis.io/micronotes/well-known/micronotes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/micronotes-well-known.yml
- group: other
  href: https://artifacts.apis.io/micronotes/hosts/micronotes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/micronotes-hosts.yml
- group: other
  href: https://artifacts.apis.io/micronotes/vendors/micronotes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/micronotes-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eligen.io/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://eligen.io/blog/
- group: auth
  href: https://artifacts.apis.io/micronotes/security/micronotes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/micronotes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/micronotes/security/micronotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/micronotes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eligen.io/
created: '2026-12-16'
description: Micronotes, operating under the Eligen.io brand, provides a hyper‑personalized marketing engine that automates prescreen offers, campaign analytics, and growth optimization for credit unions and financial institutions. Founded in 2008 and based in Boston, the company leverages predictive analytics to increase loan bookings and member acquisition, delivering tailored digital experiences across the lending lifecycle.
image: https://i0.wp.com/eligen.io/wp-content/uploads/2026/06/Eligen-FeaturedImage.png?fit=1200%2C628&ssl=1
layout: provider
mcp_servers:
- description: Remote MCP server at eligen.io.
  name: Micronotes MCP Server
  slug: micronotes-mcp-yml
modified: '2026-12-16'
name: Micronotes
nav: Providers
network: true
overview: 'Micronotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Fintech, Personalization, Analytics, and Credit Union.


  The Micronotes catalog on APIs.io includes 1 Spectral governance ruleset.


  Micronotes'' developer surface includes engineering blog and 16 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Micronotes API Rules
  rule_count: 31
  severity_counts:
    error: 25
    hint: 0
    info: 5
    warn: 1
  slug: micronotes-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 20.4
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 40.7
    developer_ergonomics: 2.3
    discoverability: 78.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Micronotes Domain Security
  slug: micronotes-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Micronotes Vulnerability Disclosure
  slug: micronotes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: micronotes
tags:
- Marketing
- Fintech
- Personalization
- Analytics
- Credit Union
website: https://eligen.io/
---
