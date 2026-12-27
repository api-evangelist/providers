---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 2
  name: COMPAMIR Agentic Access
  operation_count: 6
  slug: compamir-com-agentic-access
  summary_line: 6 operations · 2 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Free, unauthenticated Streamable HTTP MCP server exposing read-only tools (search_events, get_event, list_conflicts) over COMPAMIR news events; listed in the MCP Registry as com.compamir/news.
  name: COMPAMIR MCP Server
  slug: compamir-mcp-server
- baseURL: https://api.compamir.com
  baseurl_source: declared
  description: The Conflicts API from COMPAMIR — 1 operation(s) for conflicts.
  name: COMPAMIR Conflicts API
  slug: compamir-com-conflicts-api
- baseURL: https://api.compamir.com
  baseurl_source: declared
  description: The Events API from COMPAMIR — 2 operation(s) for events.
  name: COMPAMIR Events API
  slug: compamir-com-events-api
- baseURL: https://api.compamir.com
  baseurl_source: declared
  description: The Keys API from COMPAMIR — 2 operation(s) for keys.
  name: COMPAMIR Keys API
  slug: compamir-com-keys-api
- baseURL: https://api.compamir.com
  baseurl_source: declared
  description: The Meta API from COMPAMIR — 1 operation(s) for meta.
  name: COMPAMIR Meta API
  slug: compamir-com-meta-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/compamir-com/capabilities/compamir-com-capability-edges.yml
  title: COMPAMIR Business Capability Map
  type: CapabilityMap
  url: capabilities/compamir-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/compamir-com/agentic-access/compamir-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compamir-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/compamir-com/rate-limits/compamir-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compamir-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/compamir-com/plans/compamir-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compamir-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/rules/compamir-com-rules.yml
  title: ''
  type: Spectral
  url: rules/compamir-com-rules.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/json-ld/compamir-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compamir-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/compamir-com/vocabulary/compamir-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compamir-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/data-model/compamir-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compamir-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/conventions/compamir-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compamir-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/compamir-com/lifecycle/compamir-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/compamir-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/lifecycle/compamir-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compamir-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/errors/compamir-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/compamir-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/errors/compamir-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compamir-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compamir-com/conformance/compamir-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compamir-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/compamir-com/overlays/compamir-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/compamir-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/compamir-com/llms/compamir-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compamir-com-llms.txt
- group: build
  href: https://artifacts.apis.io/compamir-com/mcp/compamir-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/compamir-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/compamir-com/mcp/compamir-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compamir-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/compamir-com/hosts/compamir-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compamir-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/compamir-com/vendors/compamir-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compamir-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/compamir-com/authentication/compamir-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compamir-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/compamir-com/security/compamir-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compamir-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compamir.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://compamir.com/data.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compamir.com/data-terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compamir.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/compamir-com/terms/compamir-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compamir-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compamir-com/privacy/compamir-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compamir-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/compamir-com/data-license/compamir-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compamir-com-data-license.yml
created: '2026-11-04'
description: COMPAMIR is a bilingual (Japanese and English) news comparison service that collects public reporting, deduplicates multiple articles about the same story into a single event, and flags where sources disagree on numbers, causes or actors, with source links on every item. Through COMPAMIR Data it offers a read-only REST API at api.compamir.com (free API key, Bearer auth, OpenAPI at /openapi.json) and a free, unauthenticated Streamable HTTP MCP server at https://api.compamir.com/mcp with three read-only tools (search_events, get_event, list_conflicts), listed in the MCP Registry as com.compamir/news. It also runs COMPAMIR Pricing, a SaaS pricing comparison catalog.
image: https://compamir.com/og-image.png
jsonld:
- class_count: 1
  name: Compamir Com Context
  property_count: 1
  slug: compamir-com-context
layout: provider
mcp_servers:
- description: Official COMPAMIR remote MCP server (Streamable HTTP), read-only, no API key required. Listed in the official MCP Registry as com.compamir/news and advertised in https://compamir.com/llms.txt.
  name: COMPAMIR MCP Server
  slug: compamir-mcp-server
modified: '2026-11-04'
name: COMPAMIR
nav: Providers
network: true
overview: 'COMPAMIR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Conflicts API, Events API, Keys API, and 2 more. Tagged areas include Company, News, Media Monitoring, Fact Comparison, and MCP.


  The COMPAMIR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  COMPAMIR''s developer surface includes authentication and 28 more developer resources.'
plans:
- name: COMPAMIR Plans Pricing
  plan_count: 3
  slug: compamir-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: COMPAMIR Rate Limits
  slug: compamir-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: COMPAMIR API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: compamir-com-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.66
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 54.4
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: COMPAMIR Authentication
  slug: compamir-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: COMPAMIR Domain Security
  slug: compamir-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: compamir-com
tags:
- Company
- News
- Media Monitoring
- Fact Comparison
- MCP
- AI Agents
- Japanese
- REST API
website: https://compamir.com/
---
