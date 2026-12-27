---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vendr Agentic Access
  operation_count: 6
  slug: vendr-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: The Vendr Model Context Protocol (MCP) server exposes Vendr pricing intelligence to AI agents via the MCP standard. It provides tools for searching the product catalog, retrieving custom price estimat
  name: Vendr MCP Server
  slug: vendr-mcp
- baseURL: https://api.vendr.com
  baseurl_source: declared
  description: Search and retrieve software product catalog data
  name: Vendr Catalog API
  slug: vendr-catalog-api
- baseURL: https://api.vendr.com
  baseurl_source: declared
  description: Fair price estimates and negotiation insights
  name: Vendr Pricing API
  slug: vendr-pricing-api
- baseURL: https://api.vendr.com
  baseurl_source: declared
  description: Define and submit purchase scope requirements
  name: Vendr Scope API
  slug: vendr-scope-api
- baseURL: https://api.vendr.com
  baseurl_source: declared
  description: Subscribe to and manage event notifications
  name: Vendr Webhooks API
  slug: vendr-webhooks-api
artifact_total: 29
collections:
- collection_type: open
  name: Vendr OpenPrice Catalog API
  slug: open-vendr-catalog-api
- collection_type: open
  name: Vendr OpenPrice Catalog Pricing API
  slug: open-vendr-pricing-api
- collection_type: open
  name: Vendr OpenPrice Catalog Scope API
  slug: open-vendr-scope-api
- collection_type: open
  name: Vendr OpenPrice Catalog Webhooks API
  slug: open-vendr-webhooks-api
- collection_type: open
  name: Vendr OpenPrice API
  slug: open-vendr
common:
- group: other
  href: https://artifacts.apis.io/vendr/capabilities/vendr-capability-edges.yml
  title: Vendr Business Capability Map
  type: CapabilityMap
  url: capabilities/vendr-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vendr/plans/vendr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vendr-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/vendr/finops/vendr-finops.yml
  title: ''
  type: FinOps
  url: finops/vendr-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/vendrinc/vendr-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/vendrinc/vendr-mcp/releases
- group: agent
  href: https://artifacts.apis.io/vendr/agentic-access/vendr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vendr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vendr/security/vendr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vendr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vendr/security/vendr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vendr/authentication/vendr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vendr-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vendr-co
- group: company
  title: ''
  type: Website
  url: https://www.vendr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.vendr.com/docs/introduction
- group: commercial
  title: ''
  type: PricingPage
  url: https://www.vendr.com/pricing-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vendrinc
- group: operate
  title: ''
  type: Support
  url: mailto:developers@vendr.com
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.vendr.com/docs/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://developers.vendr.com/docs/introduction
- group: build
  title: ''
  type: Integrations
  url: https://www.vendr.com/integrations
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/vendrinc/vendr-mcp
- group: company
  title: ''
  type: Blog
  url: https://vendr.com/blog
- group: other
  href: https://artifacts.apis.io/vendr/compliance/vendr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vendr-compliance.yml
created: '2026-03-16'
description: Vendr is a SaaS procurement intelligence platform that helps businesses manage software spending through data-driven pricing insights and negotiation guidance. The Vendr API (OpenPrice API) provides access to real contract pricing data from 200,000+ verified software agreements across 20,000+ products, enabling developers to embed fair pricing estimates, negotiation insights, product catalog data, and purchase scope management into their applications.
examples:
- key_count: 2
  name: Vendr Create Webhook Example
  slug: vendr-create-webhook-example
- key_count: 2
  name: Vendr Get Pricing Estimate Example
  slug: vendr-get-pricing-estimate-example
- key_count: 2
  name: Vendr Search Catalog Example
  slug: vendr-search-catalog-example
- key_count: 2
  name: Vendr Submit Scope Example
  slug: vendr-submit-scope-example
finops:
- has_sources: false
  method: generated
  name: Vendr Finops
  primary_unit: request
  service_category: API
  slug: vendr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vendr.png
json_schemas:
- name: Vendr Catalog Product
  property_count: 7
  slug: vendr-catalog-product
- name: Vendr Pricing Response
  property_count: 7
  slug: vendr-pricing-response
json_structures:
- name: Vendr Pricing Response Structure
  property_count: 0
  slug: vendr-pricing-response-structure
jsonld:
- class_count: 32
  name: Vendr Context
  property_count: 1
  slug: vendr-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.vendr.com over HTTP.
  name: Vendr MCP Server
  slug: vendr
modified: '2026-05-19'
name: Vendr
nav: Providers
network: true
overview: 'Vendr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Pricing API, Scope API, and 2 more. Tagged areas include Pricing, Procurement, Software-as-a-Service, Software Spend Management, and Negotiation.


  The Vendr catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vendr''s developer surface includes authentication, documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: Vendr Plans Pricing
  plan_count: 3
  slug: vendr-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Vendr Rate Limits
  slug: vendr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vendr — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vendr-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Vendr API Rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 7
  slug: vendr-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.97
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 72.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 41.0
  provenance:
    agentic_access: derived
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
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vendr/vendr-2026-06-20T200912.png
security:
- kind: authentication
  name: Vendr Authentication
  slug: vendr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vendr Domain Security
  slug: vendr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vendr Trust Center
  slug: vendr-trust-center
  summary_line: SOC 2, GDPR
slug: vendr
tags:
- Pricing
- Procurement
- Software-as-a-Service
- Software Spend Management
- Negotiation
website: https://www.vendr.com/
---
