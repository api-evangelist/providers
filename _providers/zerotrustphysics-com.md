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
    agent_skills: false
    agentic_access: false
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Zero Trust Physics services as described in the documentation.
  name: Protocol Company API
  slug: protocol-company-api
- baseURL: https://mcp.zerotrustphysics.com
  baseurl_source: declared
  description: Protocol Company API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Protocol Company API
  slug: zerotrustphysics-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/zerotrustphysics-com/plans/zerotrustphysics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zerotrustphysics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zerotrustphysics-com/rules/zerotrustphysics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zerotrustphysics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zerotrustphysics-com/json-ld/zerotrustphysics-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zerotrustphysics-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zerotrustphysics-com/vocabulary/zerotrustphysics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zerotrustphysics-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zerotrustphysics-com/data-model/zerotrustphysics-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zerotrustphysics-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://zerotrustphysics.com/support/
- group: design
  href: https://artifacts.apis.io/zerotrustphysics-com/conformance/zerotrustphysics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zerotrustphysics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zerotrustphysics-com/llms/zerotrustphysics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerotrustphysics-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zerotrustphysics-com/mcp/zerotrustphysics-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zerotrustphysics-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zerotrustphysics-com/well-known/zerotrustphysics-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zerotrustphysics-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zerotrustphysics-com/well-known/zerotrustphysics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zerotrustphysics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zerotrustphysics-com/hosts/zerotrustphysics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zerotrustphysics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zerotrustphysics-com/vendors/zerotrustphysics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zerotrustphysics-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zerotrustphysics.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://zerotrustphysics.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zerotrustphysics.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://zerotrustphysics.com/docs/
- group: auth
  href: https://artifacts.apis.io/zerotrustphysics-com/security/zerotrustphysics-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zerotrustphysics-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zerotrustphysics-com/security/zerotrustphysics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerotrustphysics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zerotrustphysics.com/
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://zerotrustphysics.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Protocol Company builds AI-native physics environments for post‑training agents. It offers a library of real‑world coupled physical systems – such as a liquid‑cooled AI compute rack, spacecraft bus, robotic lab cell, and nuclear core – each with tasks and verifiers that provide deterministic, physics‑based rewards. Customers can purchase flagship task packs or custom environments, integrate the open Vivarium MCP endpoint, and receive support via email. The company targets AI research labs and enterprises seeking trustworthy simulation environments.
image: https://zerotrustphysics.com/og.png
json_schemas:
- name: PostMcpOpenRequest
  property_count: 3
  slug: zerotrustphysics-com-post-mcp-open-request
- name: PostMcpRequest
  property_count: 4
  slug: zerotrustphysics-com-post-mcp-request
jsonld:
- class_count: 2
  name: Zerotrustphysics Com Context
  property_count: 4
  slug: zerotrustphysics-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zerotrustphysics.com.
  name: Protocol Company MCP Server
  slug: zerotrustphysics-com-mcp-yml
modified: '2026-11-29'
name: Protocol Company
nav: Providers
network: true
overview: 'Protocol Company is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Simulation, Physics, Machine Learning, and Enterprise.


  The Protocol Company catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Protocol Company''s developer surface includes support, documentation, and 18 more developer resources.'
plans:
- name: Protocol Company Plans Pricing
  plan_count: 4
  slug: zerotrustphysics-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Protocol Company API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: zerotrustphysics-com-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 28.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 14.0
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protocol Company Domain Security
  slug: zerotrustphysics-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Protocol Company Vulnerability Disclosure
  slug: zerotrustphysics-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zerotrustphysics-com
tags:
- Artificial Intelligence
- Simulation
- Physics
- Machine Learning
- Enterprise
website: https://zerotrustphysics.com/
---
