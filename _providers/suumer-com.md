---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Suumer Agentic Access
  operation_count: 1
  slug: suumer-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://suumer.com/api/v1
  baseurl_source: declared
  description: Keyless JSON feed of local US events by town, ZIP or coordinates and date range, with category, status and checkedSince filters and cursor pagination; each event links its Suumer page and source.
  name: Suumer Events API
  slug: events-api
- description: 'Remote Model Context Protocol add-on for AI tools, no sign-in: find_events searches local events and report_listing_problem flags a wrong listing for human review.'
  name: Suumer MCP Server
  slug: mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/suumer-com/plans/suumer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suumer-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/suumer-com/agentic-access/suumer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suumer-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/suumer-com/rules/suumer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/suumer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/suumer-com/conventions/suumer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suumer-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/suumer-com/errors/suumer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suumer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suumer-com/conformance/suumer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suumer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suumer-com/llms/suumer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suumer-com-llms.txt
- group: build
  href: https://artifacts.apis.io/suumer-com/mcp/suumer-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/suumer-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/suumer-com/hosts/suumer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suumer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/suumer-com/vendors/suumer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suumer-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/suumer-com/security/suumer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suumer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suumer.com
- group: docs
  title: ''
  type: Documentation
  url: https://suumer.com/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suumer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suumer.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://suumer.com/ai-feedback
- group: docs
  title: ''
  type: APIReference
  url: https://suumer.com/openapi.json
created: '2026-12-17'
description: Suumer is a free listing of things to do near US towns on a given day, with each event checked against the page it came from. It publishes a public, keyless JSON events feed described in OpenAPI 3.1 and a remote Model Context Protocol add-on for AI tools that finds events and accepts listing-problem reports.
image: https://suumer.com/share-card.png?v=rect-1109
layout: provider
mcp_servers:
- description: Remote MCP server at suumer.com; 2 tools listed.
  name: Suumer MCP Server
  slug: suumer
modified: '2026-12-17'
name: Suumer
nav: Providers
network: true
overview: 'Suumer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Events API, and 1 more. Tagged areas include Company, Event, Local Events, Things To Do, and Open Data.


  The Suumer catalog on APIs.io includes 1 Spectral governance ruleset.


  Suumer''s developer surface includes documentation, support, API reference, and 14 more developer resources.'
plans:
- name: Suumer Plans Pricing
  plan_count: 1
  slug: suumer-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Suumer Rate Limits
  slug: suumer-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Suumer API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: suumer-com-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 13.3
      score: 14.8
      weight: 0.15
    base: 31.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.89
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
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
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Suumer Domain Security
  slug: suumer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: suumer-com
tags:
- Company
- Event
- Local Events
- Things To Do
- Open Data
- MCP
- United States
website: https://suumer.com
---
