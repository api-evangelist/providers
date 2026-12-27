---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Dwell Agentic Access
  operation_count: 4
  slug: the-dwell-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://the-dwell.com/api/v1
  baseurl_source: declared
  description: 'Free, keyless, read-only JSON for every number published on The Dwell: the API index, latest readings of every series, headline statistics, and the full dated history of any one series. Fair use is 30'
  name: The Dwell Data API
  slug: the-dwell-data-api
- description: 'Remote MCP server (Streamable HTTP, no authentication) exposing The Dwell data as read-only tools for AI assistants: search, get_latest, get_series, fetch and get_stats.'
  name: The Dwell MCP Server
  slug: the-dwell-mcp-server
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/the-dwell-com/agentic-access/the-dwell-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-dwell-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/the-dwell-com/rate-limits/the-dwell-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-dwell-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-dwell-com/plans/the-dwell-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-dwell-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-dwell-com/rules/the-dwell-com-rules.yml
  title: ''
  type: Spectral
  url: rules/the-dwell-com-rules.yml
- group: design
  href: https://artifacts.apis.io/the-dwell-com/conventions/the-dwell-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-dwell-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-dwell-com/errors/the-dwell-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-dwell-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-dwell-com/conformance/the-dwell-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-dwell-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-dwell-com/llms/the-dwell-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-dwell-com-llms.txt
- group: build
  href: https://artifacts.apis.io/the-dwell-com/mcp/the-dwell-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/the-dwell-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/the-dwell-com/hosts/the-dwell-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-dwell-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-dwell-com/vendors/the-dwell-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-dwell-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-dwell-com/security/the-dwell-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-dwell-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://the-dwell.com
- group: docs
  title: ''
  type: Documentation
  url: https://the-dwell.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://the-dwell.com/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://the-dwell.com/updates
- group: operate
  title: ''
  type: Support
  url: https://the-dwell.com/contact
- group: agent
  title: ''
  type: LLMsTxt
  url: https://the-dwell.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://the-dwell.com/issues
- group: company
  title: ''
  type: BlogRSS
  url: https://the-dwell.com/rss.xml
created: '2026-12-16'
description: 'The Dwell (the-dwell.com) publishes U.S. port congestion and container dwell data: vessel queues, container dwell, rail backlogs and cargo volumes at major U.S. ports, from port authority and federal data. Every published number is available as free keyless JSON (CORS open, OpenAPI 3.1) and through a no-key remote MCP server, with an llms.txt index and Markdown twins of every page. One of seven sister sites from the same publisher, each profiled as its own provider.'
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at the-dwell.com over streamable HTTP; 5 tools listed.
  name: The Dwell Data MCP server
  slug: the-dwell-data-mcp-server
modified: '2026-12-16'
name: The Dwell
nav: Providers
network: true
overview: 'The Dwell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Company, Ports, Logistics, Shipping, and Supply Chain.


  The The Dwell catalog on APIs.io includes 1 Spectral governance ruleset.


  The Dwell''s developer surface includes documentation, API reference, changelog, support, engineering blog, and 15 more developer resources.'
plans:
- name: The Dwell Plans Pricing
  plan_count: 1
  slug: the-dwell-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: The Dwell Rate Limits
  slug: the-dwell-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: The Dwell API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: the-dwell-com-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 13.3
      score: 6.0
      weight: 0.15
    base: 36.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: The Dwell Domain Security
  slug: the-dwell-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-dwell-com
tags:
- Company
- Ports
- Logistics
- Shipping
- Supply Chain
- Open Data
- MCP
website: https://the-dwell.com
---
