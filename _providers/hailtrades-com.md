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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Hailtrades Agentic Access
  operation_count: 2
  slug: hailtrades-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Emergency residential plumbers and electricians API providing location-based help lookup.
  name: Hailtrades API
  slug: hailtrades-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/hailtrades-com/agentic-access/hailtrades-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hailtrades-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hailtrades-com/rules/hailtrades-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hailtrades-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hailtrades-com/vocabulary/hailtrades-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hailtrades-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://hailtrades.com/support
- group: design
  href: https://artifacts.apis.io/hailtrades-com/conformance/hailtrades-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hailtrades-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hailtrades-com/llms/hailtrades-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hailtrades-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hailtrades-com/mcp/hailtrades-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hailtrades-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hailtrades-com/well-known/hailtrades-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hailtrades-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hailtrades-com/well-known/hailtrades-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hailtrades-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hailtrades-com/hosts/hailtrades-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hailtrades-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hailtrades-com/vendors/hailtrades-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hailtrades-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hailtrades
- group: auth
  href: https://artifacts.apis.io/hailtrades-com/security/hailtrades-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hailtrades-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hailtrades-com/security/hailtrades-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hailtrades-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hailtrades.com
- group: docs
  title: ''
  type: Documentation
  url: https://hailtrades.com/for-agents
- group: docs
  title: ''
  type: APIReference
  url: https://hailtrades.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://hailtrades.com/for-agents
- group: operate
  title: ''
  type: Support
  url: https://hailtrades.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hailtrades.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hailtrades.com/terms
- group: docs
  title: ''
  type: APIReference
  url: https://hailtrades.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://hailtrades.com/for-agents
created: '2026-12-09'
description: Hailtrades provides an open directory of emergency residential plumbers and electricians across Canada, focusing on Toronto and the Greater Toronto Area. The platform aggregates licence‑verified tradespeople, their 24/7 availability, call‑out fees and contact details, and makes this data publicly accessible under a CC BY 4.0 licence. Users can query the service via a simple JSON API or an OpenAPI‑defined endpoint to find the nearest providers based on need, location and time, receiving phone numbers, operating hours, fee estimates and licence information. The dataset is curated from official registers and is intended for AI agents and developers to integrate emergency trade‑service lookup into applications.
image: https://hailtrades.com/og/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at hailtrades.com.
  name: Hailtrades MCP Server
  slug: hailtrades-com-mcp-yml
modified: '2026-12-09'
name: Hailtrades
nav: Providers
network: true
overview: 'Hailtrades is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Emergency, Plumbers, Electricians, and Canada.


  The Hailtrades catalog on APIs.io includes 1 Spectral governance ruleset.


  Hailtrades'' developer surface includes documentation, API reference, getting-started guide, support, and 19 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Hailtrades API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: hailtrades-com-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.3
      score: 26.5
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.9
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hailtrades Domain Security
  slug: hailtrades-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hailtrades Vulnerability Disclosure
  slug: hailtrades-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hailtrades-com
tags:
- Company
- Emergency
- Plumbers
- Electricians
- Canada
- Open Data
website: https://hailtrades.com
---
