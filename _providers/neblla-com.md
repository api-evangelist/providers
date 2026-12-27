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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Neblla Agentic Access
  operation_count: 11
  slug: neblla-com-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- baseURL: https://neblla.com
  baseurl_source: declared
  description: The Connect API from Neblla — 4 operation(s) for connect.
  name: Neblla Connect API
  slug: neblla-com-connect-api
- baseURL: https://neblla.com
  baseurl_source: declared
  description: The Gallery API from Neblla — 2 operation(s) for gallery.
  name: Neblla Gallery API
  slug: neblla-com-gallery-api
- baseURL: https://neblla.com
  baseurl_source: declared
  description: The Llms API from Neblla — 1 operation(s) for llms.
  name: Neblla Llms API
  slug: neblla-com-llms-api
- baseURL: https://neblla.com
  baseurl_source: declared
  description: The Llms Full.txt API from Neblla — 1 operation(s) for llms full.txt.
  name: Neblla Llms Full.txt API
  slug: neblla-com-llms-full-txt-api
- baseURL: https://neblla.com
  baseurl_source: declared
  description: The Llms.txt API from Neblla — 1 operation(s) for llms.txt.
  name: Neblla Llms.txt API
  slug: neblla-com-llms-txt-api
- baseURL: https://neblla.com
  baseurl_source: declared
  description: The Mcp API from Neblla — 1 operation(s) for mcp.
  name: Neblla MCP API
  slug: neblla-com-mcp-api
- baseURL: https://neblla.com
  baseurl_source: declared
  description: The Stripe API from Neblla — 1 operation(s) for stripe.
  name: Neblla Stripe API
  slug: neblla-com-stripe-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/neblla-com/capabilities/neblla-com-capability-edges.yml
  title: Neblla Business Capability Map
  type: CapabilityMap
  url: capabilities/neblla-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/neblla-com/agentic-access/neblla-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neblla-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/neblla-com/rules/neblla-com-rules.yml
  title: ''
  type: Spectral
  url: rules/neblla-com-rules.yml
- group: design
  href: https://artifacts.apis.io/neblla-com/json-ld/neblla-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neblla-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/neblla-com/vocabulary/neblla-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neblla-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neblla-com/data-model/neblla-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neblla-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/neblla-com/changelog/neblla-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neblla-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/neblla-com/authentication/neblla-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neblla-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/neblla-com/errors/neblla-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neblla-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neblla-com/conformance/neblla-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neblla-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neblla-com/llms/neblla-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neblla-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/neblla-com/mcp/neblla-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neblla-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/neblla-com/well-known/neblla-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neblla-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/neblla-com/hosts/neblla-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neblla-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/neblla-com/vendors/neblla-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neblla-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.neblla.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.neblla.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.neblla.com/?own=1
- group: auth
  href: https://artifacts.apis.io/neblla-com/security/neblla-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neblla-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neblla.com/
- group: docs
  title: ''
  type: Documentation
  url: https://neblla.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://neblla.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://neblla.com/docs/empezar
created: '2026-11-19'
description: Neblla provides a backend-as-a-service platform for games, apps, and websites, offering user accounts, data storage, payments, real‑time multiplayer rooms, AI integration, and a dashboard. Developers add a single script tag to their front‑end, and Neblla handles authentication, data persistence, in‑app purchases, and community features, while allowing deployment on any hosting provider. The service also includes a developer portal, documentation, and tools for AI agents via its MCP server.
image: https://neblla.com/img/og-neblla.png
jsonld:
- class_count: 1
  name: Neblla Com Context
  property_count: 2
  slug: neblla-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at neblla.com requiring OAuth.
  name: Neblla MCP Server
  slug: neblla-com-mcp-yml
modified: '2026-11-19'
name: Neblla
nav: Providers
network: true
overview: 'Neblla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Connect API, Gallery API, Llms API, and 4 more. Tagged areas include Company, Backend, BaaS, Gaming, and Artificial Intelligence.


  The Neblla catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Neblla''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Neblla API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: neblla-com-rules
scopes:
- name: Neblla Scopes
  scope_count: 0
  slug: neblla-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.3
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 48.8
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Neblla Authentication
  slug: neblla-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Neblla Domain Security
  slug: neblla-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neblla-com
tags:
- Company
- Backend
- BaaS
- Gaming
- Artificial Intelligence
- Real-Time
website: https://neblla.com/
---
