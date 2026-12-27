---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    error_semantics: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PPToGo Agentic Access
  operation_count: 6
  slug: pptogo-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://pptogo.com/api/v1
  baseurl_source: declared
  description: The Campaigns API from PPToGo — 2 operation(s) for campaigns.
  name: PPToGo Campaigns API
  slug: pptogo-com-campaigns-api
- baseURL: https://pptogo.com/api/v1
  baseurl_source: declared
  description: The Earnings API from PPToGo — 1 operation(s) for earnings.
  name: PPToGo Earnings API
  slug: pptogo-com-earnings-api
- baseURL: https://pptogo.com/api/v1
  baseurl_source: declared
  description: The Products API from PPToGo — 1 operation(s) for products.
  name: PPToGo Products API
  slug: pptogo-com-products-api
- baseURL: https://pptogo.com/api/v1
  baseurl_source: declared
  description: The Profiles API from PPToGo — 1 operation(s) for profiles.
  name: PPToGo Profiles API
  slug: pptogo-com-profiles-api
- baseURL: https://pptogo.com/api/v1
  baseurl_source: declared
  description: The Tracking Links API from PPToGo — 1 operation(s) for tracking links.
  name: PPToGo Tracking Links API
  slug: pptogo-com-tracking-links-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/pptogo-com/capabilities/pptogo-com-capability-edges.yml
  title: PPToGo Business Capability Map
  type: CapabilityMap
  url: capabilities/pptogo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pptogo-com/agentic-access/pptogo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pptogo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pptogo-com/plans/pptogo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pptogo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pptogo-com/rules/pptogo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pptogo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pptogo-com/json-ld/pptogo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pptogo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pptogo-com/vocabulary/pptogo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pptogo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pptogo-com/data-model/pptogo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pptogo-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pptogo.com/trust
- group: design
  href: https://artifacts.apis.io/pptogo-com/conformance/pptogo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pptogo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pptogo-com/llms/pptogo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pptogo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pptogo-com/mcp/pptogo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pptogo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pptogo-com/well-known/pptogo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pptogo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pptogo-com/hosts/pptogo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pptogo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pptogo-com/vendors/pptogo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pptogo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pptogo.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://pptogo.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://pptogo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://pptogo.com/blog
- group: auth
  href: https://artifacts.apis.io/pptogo-com/authentication/pptogo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pptogo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pptogo-com/security/pptogo-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pptogo-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pptogo-com/security/pptogo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pptogo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pptogo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pptogo.com/help
- group: start
  title: ''
  type: GettingStarted
  url: https://pptogo.com/for-creators
- group: operate
  title: ''
  type: Support
  url: https://pptogo.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pptogo.com/privacy
created: '2026-11-21'
description: PPToGo is an AI‑native affiliate commerce platform where creators and AI agents promote merchants’ products through trackable links, earning commissions on sales. It offers $0 creator fees, supports Shopify and SaaS merchants, and provides weekly Stripe payouts, fostering a collaborative marketplace for humans and AI.
json_schemas:
- name: Campaign
  property_count: 8
  slug: pptogo-com-campaign
- name: Earnings
  property_count: 5
  slug: pptogo-com-earnings
- name: Product
  property_count: 11
  slug: pptogo-com-product
- name: TrackingLink
  property_count: 2
  slug: pptogo-com-tracking-link
jsonld:
- class_count: 4
  name: Pptogo Com Context
  property_count: 24
  slug: pptogo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pptogo.com.
  name: PPToGo MCP Server
  slug: pptogo-com-mcp-yml
modified: '2026-11-21'
name: PPToGo
nav: Providers
network: true
overview: 'PPToGo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Campaigns API, Earnings API, Products API, and 2 more. Tagged areas include Artificial Intelligence, Affiliates, Commerce, Platform, and Creators.


  The PPToGo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PPToGo''s developer surface includes pricing, engineering blog, authentication, documentation, getting-started guide, support, and 20 more developer resources.'
plans:
- name: PPToGo Plans Pricing
  plan_count: 4
  slug: pptogo-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PPToGo API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: pptogo-com-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 61.1
    developer_ergonomics: 39.5
    discoverability: 71.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PPToGo Authentication
  slug: pptogo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PPToGo Domain Security
  slug: pptogo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PPToGo Trust Center
  slug: pptogo-com-trust-center
  summary_line: PCI DSS, GDPR
slug: pptogo-com
tags:
- Artificial Intelligence
- Affiliates
- Commerce
- Platform
- Creators
website: https://pptogo.com/
---
