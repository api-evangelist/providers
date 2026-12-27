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
    agent_skills: verified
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Finout Agentic Access
  operation_count: 15
  slug: finout-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://app.finout.io/v1
  baseurl_source: declared
  description: Query and analyze costs using Finout Views
  name: Finout Cost API
  slug: finout-cost-api
- baseURL: https://app.finout.io/v1
  baseurl_source: declared
  description: Retrieve CostGuard scans and recommendations
  name: Finout CostGuard API
  slug: finout-costguard-api
- baseURL: https://app.finout.io/v1
  baseurl_source: declared
  description: Query and create notification endpoints
  name: Finout Endpoints API
  slug: finout-endpoints-api
- baseURL: https://app.finout.io/v1
  baseurl_source: declared
  description: Query MegaBill keys, values, and metadata for building filters
  name: Finout Query Language API
  slug: finout-query-language-api
- baseURL: https://app.finout.io/v1
  baseurl_source: declared
  description: Manage metadata for virtual tags
  name: Finout Virtual Tag Metadata API
  slug: finout-virtual-tag-metadata-api
- baseURL: https://app.finout.io/v1
  baseurl_source: declared
  description: Create, retrieve, update, and delete Virtual Tag configurations
  name: Finout Virtual Tags API
  slug: finout-virtual-tags-api
artifact_total: 35
collections:
- collection_type: postman
  name: Finout Cost API
  slug: postman-finout-cost-api
- collection_type: postman
  name: Finout Cost CostGuard API
  slug: postman-finout-costguard-api
- collection_type: postman
  name: Finout Cost Endpoints API
  slug: postman-finout-endpoints-api
- collection_type: postman
  name: Finout Cost Query Language API
  slug: postman-finout-query-language-api
- collection_type: postman
  name: Finout Cost Virtual Tag Metadata API
  slug: postman-finout-virtual-tag-metadata-api
- collection_type: postman
  name: Finout Cost Virtual Tags API
  slug: postman-finout-virtual-tags-api
- collection_type: open
  name: Finout API
  slug: open-finout-api
- collection_type: open
  name: Finout Cost API
  slug: open-finout-cost-api
- collection_type: open
  name: Finout Cost CostGuard API
  slug: open-finout-costguard-api
- collection_type: open
  name: Finout Cost Endpoints API
  slug: open-finout-endpoints-api
- collection_type: open
  name: Finout Cost Query Language API
  slug: open-finout-query-language-api
- collection_type: open
  name: Finout Cost Virtual Tag Metadata API
  slug: open-finout-virtual-tag-metadata-api
- collection_type: open
  name: Finout Cost Virtual Tags API
  slug: open-finout-virtual-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/finout/plans/finout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/finout/rate-limits/finout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finout/finops/finout-finops.yml
  title: ''
  type: FinOps
  url: finops/finout-finops.yml
- group: other
  href: https://artifacts.apis.io/finout/capabilities/finout-capability-edges.yml
  title: Finout Business Capability Map
  type: CapabilityMap
  url: capabilities/finout-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/finout/overview
- group: agent
  href: https://artifacts.apis.io/finout/agentic-access/finout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finout-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/finout/security/finout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finout/security/finout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finout-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/finout/authentication/finout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finout-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finout-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finout-io
- group: company
  title: 'Finout: The Enterprise-Grade FinOps platform'
  type: Website
  url: https://www.finout.io/
- group: build
  title: Finouts Integrations
  type: Integrations
  url: https://www.finout.io/integrations
- group: commercial
  title: Finouts Pricing Page
  type: Pricing
  url: https://www.finout.io/pricing
- group: other
  title: Customer Stories
  type: Customers
  url: https://www.finout.io/customer-stories
- group: company
  title: Finout Blog Archive
  type: Blog
  url: https://www.finout.io/blog
- group: other
  title: Finout Events & Webinars | FinOps Insights and Best Practices
  type: Events
  url: https://www.finout.io/events-and-webinars
- group: other
  title: none
  type: WhitePapers
  url: https://www.finout.io/hubfs/White%20Papers/Whitepaper%20_%20website25_02.pdf
- group: company
  title: About Finout
  type: About
  url: https://www.finout.io/about/
- group: docs
  title: Finout Documentation | Finout Docs
  type: Documentation
  url: https://docs.finout.io/
- group: auth
  title: Compliance
  type: Compliance
  url: https://www.finout.io/compliance
- group: learn
  title: Finout Events & Webinars | FinOps Insights and Best Practices
  type: Webinars
  url: https://www.finout.io/events-and-webinars
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://www.finout.io/blog/introducing-finouts-mcp-integration
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.finout.io/llms.txt
- group: other
  href: https://artifacts.apis.io/finout/compliance/finout-compliance.yml
  title: ''
  type: Attestations
  url: compliance/finout-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/finout-io/finout-kiro-power
created: '2026-01-02'
description: Finout is an enterprise-grade FinOps solution that helps companies easily allocate, manage and reduce their cloud spending across their entire infrastructure. We make costs easy to understand across any cloud infrastructure and scalefrom AI cost to Kubernetes. From Startups to enterprises, we turn cloud chaos into clarity.
finops:
- has_sources: false
  method: generated
  name: Finout Finops
  primary_unit: request
  service_category: API
  slug: finout-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finout.png
json_schemas:
- name: Finout CostGuard Scan
  property_count: 4
  slug: cost-guard-scan
- name: Finout Cost Query
  property_count: 3
  slug: cost-query
- name: Finout Endpoint
  property_count: 4
  slug: endpoint
- name: Finout Scan Recommendation
  property_count: 7
  slug: scan-recommendation
- name: Finout Virtual Tag
  property_count: 4
  slug: virtual-tag
jsonld:
- class_count: 2
  name: Finout Context
  property_count: 19
  slug: finout-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.finout.io over HTTP.
  name: Finout MCP Server
  slug: finout
modified: '2026-05-19'
name: Finout
nav: Providers
network: true
overview: 'Finout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cost API, CostGuard API, Endpoints API, and 3 more. Tagged areas include Budgets, Costs, and FinOps.


  The Finout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finout''s developer surface includes authentication, pricing, engineering blog, documentation, and 22 more developer resources.'
plans:
- name: Finout Plans Pricing
  plan_count: 3
  slug: finout-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Finout Rate Limits
  slug: finout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Finout — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: finout-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 73.4
    developer_ergonomics: 30.7
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 40.0
  provenance:
    agentic_access: derived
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
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finout/finout-2026-06-20T181223.png
security:
- kind: authentication
  name: Finout Authentication
  slug: finout-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Finout Domain Security
  slug: finout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Finout Trust Center
  slug: finout-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: finout
tags:
- Budgets
- Costs
- FinOps
website: https://www.finout.io/
---
