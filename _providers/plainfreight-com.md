---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Plain Freight Agentic Access
  operation_count: 2
  slug: plainfreight-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://plainfreight.com
  baseurl_source: declared
  description: The Offer API from Plain Freight — 1 operation(s) for offer.
  name: Plain Freight Offer API
  slug: plainfreight-com-offer-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/plainfreight-com/capabilities/plainfreight-com-capability-edges.yml
  title: Plain Freight Business Capability Map
  type: CapabilityMap
  url: capabilities/plainfreight-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/plainfreight-com/agentic-access/plainfreight-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plainfreight-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plainfreight-com/plans/plainfreight-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plainfreight-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plainfreight-com/rules/plainfreight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/plainfreight-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/plainfreight-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plainfreight-com/errors/plainfreight-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plainfreight-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plainfreight-com/conformance/plainfreight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plainfreight-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plainfreight-com/llms/plainfreight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plainfreight-com-llms.txt
- group: build
  href: https://artifacts.apis.io/plainfreight-com/mcp/plainfreight-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/plainfreight-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plainfreight-com/mcp/plainfreight-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plainfreight-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/plainfreight-com/hosts/plainfreight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plainfreight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plainfreight-com/vendors/plainfreight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plainfreight-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plainfreight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plainfreight.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://plainfreight.com/pricing
- group: start
  title: ''
  type: Login
  url: https://plainfreight.com/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://plainfreight.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://plainfreight.com/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://plainfreight.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/plainfreight-com/security/plainfreight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plainfreight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plainfreight.com/
created: '2026-11-21'
description: Plain Freight is a China‑to‑USA freight forwarding service that helps importers ship small parcels, samples, high‑value items, FBA replenishment and sub‑pallet orders. It offers door‑to‑door air and sea shipping with duties and customs clearance included in a single price, providing instant quotes without account creation. The platform emphasizes transparency, no hidden fees, and rapid price confirmation before shipment.
image: https://plainfreight.com/og?title=Freight+forwarding%2C+without+the+complexity.&v=3&sub=Small+shipments+from+China+to+the+USA.+One+all-in+price+covering+freight%2C+customs%2C+and+delivery.&img=hero
layout: provider
mcp_servers:
- description: Remote MCP server at plainfreight.com.
  name: Plain Freight MCP Server
  slug: plainfreight-com-mcp-yml
modified: '2026-11-21'
name: Plain Freight
nav: Providers
network: true
overview: 'Plain Freight publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Offer API. Tagged areas include Company, Freight, Logistics, Shipping, and China.


  The Plain Freight catalog on APIs.io includes 1 Spectral governance ruleset.


  Plain Freight''s developer surface includes pricing, documentation, changelog, API reference, and 17 more developer resources.'
plans:
- name: Plain Freight Plans Pricing
  plan_count: 2
  slug: plainfreight-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Plain Freight API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: plainfreight-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Plain Freight Domain Security
  slug: plainfreight-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-instant-offer
  slug: plainfreight-com-create-instant-offer
  url: https://artifacts.apis.io/plainfreight-com/skills/plainfreight-com-create-instant-offer.md
slug: plainfreight-com
tags:
- Company
- Freight
- Logistics
- Shipping
- China
- USA
website: https://plainfreight.com/
---
