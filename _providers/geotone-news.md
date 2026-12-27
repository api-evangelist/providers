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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Geotone Agentic Access
  operation_count: 8
  slug: geotone-news-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://geotone.news
  baseurl_source: declared
  description: The Briefings API from Geotone — 1 operation(s) for briefings.
  name: Geotone Briefings API
  slug: geotone-news-briefings-api
- baseURL: https://geotone.news
  baseurl_source: declared
  description: The Countries API from Geotone — 2 operation(s) for countries.
  name: Geotone Countries API
  slug: geotone-news-countries-api
- baseURL: https://geotone.news
  baseurl_source: declared
  description: The Outbreaks API from Geotone — 1 operation(s) for outbreaks.
  name: Geotone Outbreaks API
  slug: geotone-news-outbreaks-api
- baseURL: https://geotone.news
  baseurl_source: declared
  description: The Relations API from Geotone — 1 operation(s) for relations.
  name: Geotone Relations API
  slug: geotone-news-relations-api
- baseURL: https://geotone.news
  baseurl_source: declared
  description: The Topics API from Geotone — 2 operation(s) for topics.
  name: Geotone Topics API
  slug: geotone-news-topics-api
- baseURL: https://geotone.news
  baseurl_source: declared
  description: The Trending API from Geotone — 1 operation(s) for trending.
  name: Geotone Trending API
  slug: geotone-news-trending-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/geotone-news/capabilities/geotone-news-capability-edges.yml
  title: Geotone Business Capability Map
  type: CapabilityMap
  url: capabilities/geotone-news-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geotone-news/agentic-access/geotone-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geotone-news-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geotone-news/rules/geotone-news-rules.yml
  title: ''
  type: Spectral
  url: rules/geotone-news-rules.yml
- group: design
  href: https://artifacts.apis.io/geotone-news/errors/geotone-news-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geotone-news-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geotone-news/conformance/geotone-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geotone-news-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geotone-news/llms/geotone-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geotone-news-llms.txt
- group: build
  href: https://artifacts.apis.io/geotone-news/mcp/geotone-news-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/geotone-news-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/geotone-news/mcp/geotone-news-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/geotone-news-mcp.yml
- group: other
  href: https://artifacts.apis.io/geotone-news/hosts/geotone-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geotone-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/geotone-news/vendors/geotone-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geotone-news-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geotone.news/privacy
- group: auth
  href: https://artifacts.apis.io/geotone-news/security/geotone-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geotone-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geotone.news/
created: '2026-11-09'
description: Geotone provides a live, data‑driven wire of the world’s most significant news stories, ranking them by volume, tone, and geographic reach. Leveraging the GDELT Project, it turns millions of articles into real‑time geopolitical risk signals for analysts, AI agents, and businesses. The platform offers dashboards, timelines, alerts, and detailed analytics on topics, countries, and entities, helping users understand global media coverage and emerging events.
image: https://geotone.news/opengraph-image?26caf796580ede3c
layout: provider
mcp_servers:
- description: Remote MCP server at geotone.news.
  name: Geotone MCP Server
  slug: geotone-news-mcp-yml
modified: '2026-11-09'
name: Geotone
nav: Providers
network: true
overview: 'Geotone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Briefings API, Countries API, Outbreaks API, and 3 more. Tagged areas include Company, News, Media Analytics, Geopolitics, and Data.


  The Geotone catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Geotone API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: geotone-news-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 25.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 49.8
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/geotone-news/geotone-news-2026-12-08T211841.png
security:
- kind: domain-security
  name: Geotone Domain Security
  slug: geotone-news-domain-security
  summary_line: TLSv1.3
slug: geotone-news
tags:
- Company
- News
- Media Analytics
- Geopolitics
- Data
website: https://geotone.news/
---
