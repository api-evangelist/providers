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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: iDevice MCP provides device comparison data via a machine‑controlled protocol (MCP).
  name: iDevice MCP
  slug: idevice-mcp
- description: 'iDevice API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: iDevice API
  slug: idevice-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/idevice-com/capabilities/idevice-com-capability-edges.yml
  title: iDevice Business Capability Map
  type: CapabilityMap
  url: capabilities/idevice-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/idevice-com/rules/idevice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/idevice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/idevice-com/json-ld/idevice-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/idevice-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/idevice-com/vocabulary/idevice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/idevice-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/idevice-com/data-model/idevice-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/idevice-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/idevice-com/conformance/idevice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idevice-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/idevice-com/llms/idevice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idevice-com-llms.txt
- group: other
  href: https://artifacts.apis.io/idevice-com/a2a/idevice-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/idevice-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/idevice-com/mcp/idevice-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/idevice-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/idevice-com/well-known/idevice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idevice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/idevice-com/hosts/idevice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idevice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/idevice-com/vendors/idevice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idevice-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://idevice.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://idevice.com/phones/pixel/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://idevice.com/privacy
- group: auth
  href: https://artifacts.apis.io/idevice-com/security/idevice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idevice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idevice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://idevice.com/mcp
- group: company
  title: ''
  type: About
  url: https://idevice.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://idevice.com/prices
- group: company
  title: ''
  type: Blog
  url: https://idevice.com/news
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are served as HTML shells requiring JavaScript rendering, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://idevice.com/mcp/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: iDevice tracks the latest news, rumors, and specifications for smart glasses, watches, rings, and other wearables. It aggregates product announcements, release dates, pricing, and feature comparisons, helping consumers decide whether to buy, wait, or upgrade. The site provides detailed device overviews, side‑by‑side comparisons, and links to official sources, covering major brands like Apple, Meta, Samsung, and Google.
image: https://idevice.com/idevice-og-default.png
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: idevice-com-post-api-mcp-request
jsonld:
- class_count: 1
  name: Idevice Com Context
  property_count: 4
  slug: idevice-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at idevice.com.
  name: iDevice MCP Server
  slug: idevice-com-mcp-yml
modified: '2026-11-12'
name: iDevice
nav: Providers
network: true
overview: 'iDevice is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Wearables, Smart Glasses, Smart Watches, Consumer Tech, and Product Comparison.


  The iDevice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iDevice''s developer surface includes documentation, pricing, engineering blog, and 18 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: iDevice API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: idevice-com-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: iDevice Domain Security
  slug: idevice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: idevice-com
tags:
- Wearables
- Smart Glasses
- Smart Watches
- Consumer Tech
- Product Comparison
website: https://idevice.com/
---
