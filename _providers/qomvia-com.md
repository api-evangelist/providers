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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Qomvia Agentic Access
  operation_count: 13
  slug: qomvia-com-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://qomvia.com
  baseurl_source: declared
  description: The Badge API from Qomvia — 1 operation(s) for badge.
  name: Qomvia Badge API
  slug: qomvia-com-badge-api
- baseURL: https://qomvia.com
  baseurl_source: declared
  description: The Feed.xml API from Qomvia — 1 operation(s) for feed.xml.
  name: Qomvia Feed.xml API
  slug: qomvia-com-feed-xml-api
- baseURL: https://qomvia.com
  baseurl_source: declared
  description: The Llms.txt API from Qomvia — 1 operation(s) for llms.txt.
  name: Qomvia Llms.txt API
  slug: qomvia-com-llms-txt-api
- baseURL: https://qomvia.com
  baseurl_source: declared
  description: The Market API from Qomvia — 7 operation(s) for market.
  name: Qomvia Market API
  slug: qomvia-com-market-api
- baseURL: https://qomvia.com
  baseurl_source: declared
  description: The Oembed API from Qomvia — 1 operation(s) for oembed.
  name: Qomvia Oembed API
  slug: qomvia-com-oembed-api
- baseURL: https://qomvia.com
  baseurl_source: declared
  description: The Scan API from Qomvia — 1 operation(s) for scan.
  name: Qomvia Scan API
  slug: qomvia-com-scan-api
- baseURL: https://qomvia.com
  baseurl_source: declared
  description: The Score API from Qomvia — 1 operation(s) for score.
  name: Qomvia Score API
  slug: qomvia-com-score-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/qomvia-com/capabilities/qomvia-com-capability-edges.yml
  title: Qomvia Business Capability Map
  type: CapabilityMap
  url: capabilities/qomvia-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/qomvia-com/vocabulary/qomvia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qomvia-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qomvia-com/data-model/qomvia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qomvia-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/qomvia-com/agentic-access/qomvia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qomvia-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qomvia-com/rules/qomvia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/qomvia-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/qomvia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://qomvia.com/ai-policy
- group: design
  href: https://artifacts.apis.io/qomvia-com/errors/qomvia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qomvia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qomvia-com/conformance/qomvia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qomvia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qomvia-com/llms/qomvia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qomvia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/qomvia-com/a2a/qomvia-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/qomvia-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/qomvia-com/mcp/qomvia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qomvia-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/qomvia-com/well-known/qomvia-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qomvia-com-security.txt
- group: agent
  href: https://artifacts.apis.io/qomvia-com/well-known/qomvia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qomvia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/qomvia-com/hosts/qomvia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qomvia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qomvia-com/vendors/qomvia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qomvia-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qomvia-com/authentication/qomvia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qomvia-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qomvia-com/security/qomvia-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qomvia-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qomvia-com/security/qomvia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qomvia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qomvia.com/
created: '2026-11-22'
description: Qomvia provides an AI‑driven platform that measures and enhances brand visibility for autonomous agents. It offers tools such as MCP server access, AI monitoring, product monitoring, and a marketplace where agents can discover, name, and purchase from brands. The service includes pricing plans, dashboards, and documentation for developers to integrate with its APIs.
json_schemas:
- name: Buyer
  property_count: 0
  slug: qomvia-com-buyer
- name: CheckoutSession
  property_count: 0
  slug: qomvia-com-checkout-session
- name: OfferView
  property_count: 0
  slug: qomvia-com-offer-view
- name: SearchInput
  property_count: 0
  slug: qomvia-com-search-input
- name: ShipTo
  property_count: 0
  slug: qomvia-com-ship-to
layout: provider
mcp_servers:
- description: Remote MCP server at qomvia.com.
  name: Qomvia MCP Server
  slug: qomvia-com-mcp-yml
modified: '2026-11-22'
name: Qomvia
nav: Providers
network: true
overview: 'Qomvia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Badge API, Feed.xml API, Llms.txt API, and 4 more. Tagged areas include Artificial Intelligence, Commerce, Agent Platform, Monitoring, and Marketplace.


  The Qomvia catalog on APIs.io includes 1 Spectral governance ruleset.


  Qomvia''s developer surface includes authentication and 19 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Qomvia API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: qomvia-com-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 13.4
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Qomvia Authentication
  slug: qomvia-com-authentication
  summary_line: http/string · 2 schemes
- kind: domain-security
  name: Qomvia Domain Security
  slug: qomvia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Qomvia Vulnerability Disclosure
  slug: qomvia-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: qomvia-com-scan-and-get-score
  slug: qomvia-com-scan-and-get-score
  url: https://artifacts.apis.io/qomvia-com/skills/qomvia-com-scan-and-get-score.md
slug: qomvia-com
tags:
- Artificial Intelligence
- Commerce
- Agent Platform
- Monitoring
- Marketplace
website: https://qomvia.com/
---
