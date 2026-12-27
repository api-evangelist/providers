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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Untap Agentic Access
  operation_count: 7
  slug: untap-money-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://untap.money
  baseurl_source: declared
  description: The Agent API from Untap, for agent.
  name: Untap Agent API
  slug: untap-money-agent-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/untap-money/agentic-access/untap-money-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/untap-money-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/untap-money/rules/untap-money-rules.yml
  title: ''
  type: Spectral
  url: rules/untap-money-rules.yml
- group: design
  href: https://artifacts.apis.io/untap-money/errors/untap-money-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/untap-money-problem-types.yml
- group: design
  href: https://artifacts.apis.io/untap-money/conformance/untap-money-conformance.yml
  title: ''
  type: Conformance
  url: conformance/untap-money-conformance.yml
- group: agent
  href: https://artifacts.apis.io/untap-money/llms/untap-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/untap-money-llms.txt
- group: build
  href: https://artifacts.apis.io/untap-money/mcp/untap-money-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/untap-money-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/untap-money/mcp/untap-money-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/untap-money-mcp.yml
- group: agent
  href: https://artifacts.apis.io/untap-money/well-known/untap-money-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/untap-money-well-known.yml
- group: other
  href: https://artifacts.apis.io/untap-money/hosts/untap-money-hosts.yml
  title: ''
  type: Hosts
  url: hosts/untap-money-hosts.yml
- group: other
  href: https://artifacts.apis.io/untap-money/vendors/untap-money-vendors.yml
  title: ''
  type: Vendors
  url: vendors/untap-money-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://untap.money/open-data/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://untap.money/llms.txt
- group: auth
  href: https://artifacts.apis.io/untap-money/security/untap-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/untap-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://untap.money/
- group: docs
  title: ''
  type: Documentation
  url: https://untap.money/guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://untap.money/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://untap.money/privacy
- group: company
  title: ''
  type: Blog
  url: https://untap.money/press
created: '2026-11-27'
description: Untap helps UK consumers reclaim money owed to them from train delays, flight cancellations, TfL overcharges, parking fines, and other refunds. By uploading booking confirmations or photos of notices, the service analyses eligibility under UK refund schemes and generates claim documents for users to submit themselves. The platform provides open data, guides, and a chatbot named Nell to assist claim preparation, aiming to recover billions of pounds of unclaimed refunds across transport and public services.
image: https://untap.money/opengraph-image?315dd63cde215bff
layout: provider
mcp_servers:
- description: Remote MCP server at untap.money requiring OAuth.
  name: Untap MCP Server
  slug: untap-money-mcp-yml
modified: '2026-11-27'
name: Untap
nav: Providers
network: true
overview: 'Untap publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Finance, Consumer, Refunds, United Kingdom, and Travel.


  The Untap catalog on APIs.io includes 1 Spectral governance ruleset.


  Untap''s developer surface includes changelog, API reference, documentation, engineering blog, and 14 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Untap API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: untap-money-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Untap Domain Security
  slug: untap-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: untap-money
tags:
- Finance
- Consumer
- Refunds
- United Kingdom
- Travel
website: https://untap.money/
---
