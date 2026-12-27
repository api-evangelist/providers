---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: PriceMoved Agentic Access
  operation_count: 8
  slug: pricemoved-com-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://pricemoved.com
  baseurl_source: declared
  description: The Health API from PriceMoved — 1 operation(s) for health.
  name: PriceMoved Health API
  slug: pricemoved-com-health-api
- baseURL: https://pricemoved.com
  baseurl_source: declared
  description: The Mcp API from PriceMoved — 1 operation(s) for mcp.
  name: PriceMoved MCP API
  slug: pricemoved-com-mcp-api
- baseURL: https://pricemoved.com
  baseurl_source: declared
  description: The Product API from PriceMoved — 1 operation(s) for product.
  name: PriceMoved Product API
  slug: pricemoved-com-product-api
- baseURL: https://pricemoved.com
  baseurl_source: declared
  description: The Robots Check API from PriceMoved — 1 operation(s) for robots check.
  name: PriceMoved Robots Check API
  slug: pricemoved-com-robots-check-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/pricemoved-com/capabilities/pricemoved-com-capability-edges.yml
  title: PriceMoved Business Capability Map
  type: CapabilityMap
  url: capabilities/pricemoved-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pricemoved-com/agentic-access/pricemoved-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pricemoved-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pricemoved-com/rules/pricemoved-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pricemoved-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pricemoved-com/json-ld/pricemoved-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pricemoved-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pricemoved-com/vocabulary/pricemoved-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pricemoved-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pricemoved-com/data-model/pricemoved-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pricemoved-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pricemoved-com/errors/pricemoved-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pricemoved-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pricemoved-com/conformance/pricemoved-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pricemoved-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pricemoved-com/llms/pricemoved-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricemoved-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pricemoved-com/mcp/pricemoved-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pricemoved-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pricemoved-com/well-known/pricemoved-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pricemoved-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pricemoved-com/hosts/pricemoved-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pricemoved-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pricemoved-com/vendors/pricemoved-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pricemoved-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pricemoved-com/security/pricemoved-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricemoved-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pricemoved.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pricemoved.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://pricemoved.com/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pricemoved.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pricemoved.com/terms
created: '2026-11-21'
description: PriceMoved provides a service that monitors competitor pricing pages, generating readable diffs and concise summaries delivered via email or Slack. It respects robots.txt, offers a waitlist for notifications, and targets indie SaaS and agencies needing price change insights without heavy SEO tools. The platform aims to simplify tracking public pricing updates with minimal noise.
jsonld:
- class_count: 1
  name: Pricemoved Com Context
  property_count: 1
  slug: pricemoved-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pricemoved.com.
  name: PriceMoved MCP Server
  slug: pricemoved-com-mcp-yml
modified: '2026-11-21'
name: PriceMoved
nav: Providers
network: true
overview: 'PriceMoved publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, MCP API, Product API, and 1 more. Tagged areas include Pricing, Monitoring, Software-as-a-Service, Competitor Analysis, and Automation.


  The PriceMoved catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PriceMoved''s developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: PriceMoved API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: pricemoved-com-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 49.9
    developer_ergonomics: 16.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PriceMoved Domain Security
  slug: pricemoved-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pricemoved-com
tags:
- Pricing
- Monitoring
- Software-as-a-Service
- Competitor Analysis
- Automation
website: https://pricemoved.com/
---
