---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nearby Permits Agentic Access
  operation_count: 5
  slug: nearbypermits-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://nearbypermits.com
  baseurl_source: declared
  description: The Address API from Nearby Permits — 1 operation(s) for address.
  name: Nearby Permits Address API
  slug: nearbypermits-com-address-api
- baseURL: https://nearbypermits.com
  baseurl_source: declared
  description: The Cities API from Nearby Permits — 1 operation(s) for cities.
  name: Nearby Permits Cities API
  slug: nearbypermits-com-cities-api
- baseURL: https://nearbypermits.com
  baseurl_source: declared
  description: The Near API from Nearby Permits — 1 operation(s) for near.
  name: Nearby Permits Near API
  slug: nearbypermits-com-near-api
- baseURL: https://nearbypermits.com
  baseurl_source: declared
  description: The Permit API from Nearby Permits — 1 operation(s) for permit.
  name: Nearby Permits Permit API
  slug: nearbypermits-com-permit-api
- baseURL: https://nearbypermits.com
  baseurl_source: declared
  description: The Recent API from Nearby Permits — 1 operation(s) for recent.
  name: Nearby Permits Recent API
  slug: nearbypermits-com-recent-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/nearbypermits-com/capabilities/nearbypermits-com-capability-edges.yml
  title: Nearby Permits Business Capability Map
  type: CapabilityMap
  url: capabilities/nearbypermits-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nearbypermits-com/agentic-access/nearbypermits-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nearbypermits-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nearbypermits-com/rules/nearbypermits-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nearbypermits-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nearbypermits-com/errors/nearbypermits-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nearbypermits-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nearbypermits-com/conformance/nearbypermits-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nearbypermits-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nearbypermits-com/llms/nearbypermits-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nearbypermits-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nearbypermits-com/mcp/nearbypermits-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nearbypermits-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/nearbypermits-com/hosts/nearbypermits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nearbypermits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nearbypermits-com/vendors/nearbypermits-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nearbypermits-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nearbypermits.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://nearbypermits.com/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nearbypermits.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://nearbypermits.com/blog/
- group: auth
  href: https://artifacts.apis.io/nearbypermits-com/authentication/nearbypermits-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nearbypermits-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nearbypermits-com/security/nearbypermits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearbypermits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nearbypermits.com/
created: '2026-11-19'
description: Nearby Permits aggregates building permit data from city and county open data sources across the United States, providing a single searchable page per address. It presents permit details such as type, description, date, status, and cost in plain language, with a map of nearby permits. Data is refreshed continuously, linking back to original city records while omitting personal owner information. The service is operated by Taya Labs LLC.
image: https://nearbypermits.com/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at nearbypermits.com.
  name: Nearby Permits MCP Server
  slug: nearbypermits-com-mcp-yml
modified: '2026-11-19'
name: Nearby Permits
nav: Providers
network: true
overview: 'Nearby Permits publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Address API, Cities API, Near API, and 2 more. Tagged areas include Permits and Construction.


  The Nearby Permits catalog on APIs.io includes 1 Spectral governance ruleset.


  Nearby Permits'' developer surface includes engineering blog, authentication, and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Nearby Permits API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: nearbypermits-com-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 51.2
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Nearby Permits Authentication
  slug: nearbypermits-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Nearby Permits Domain Security
  slug: nearbypermits-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nearbypermits-com
tags:
- Permits
- Construction
website: https://nearbypermits.com/
---
