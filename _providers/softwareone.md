---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The SoftwareOne Marketplace Platform API provides programmatic access to the marketplace catalog, enabling clients and partners to browse products, manage subscriptions, track orders, and access billi
  name: SoftwareOne Marketplace Platform API
  slug: marketplace-platform-api
- description: APIs for tracking and optimizing cloud spend across AWS, Azure, and Google Cloud environments. Provides usage data, cost analytics, rightsizing recommendations, and reservation management capabilities
  name: SoftwareOne Cloud Spend Optimization API
  slug: cloud-spend-optimization
- description: APIs for software asset management (SAM) workflows including license inventory, compliance reporting, entitlement reconciliation, and vendor audit preparation across on-premises and cloud software est
  name: SoftwareOne Software Asset Management API
  slug: software-asset-management
- baseURL: https://api.platform.softwareone.com
  baseurl_source: declared
  description: Catalog item lifecycle management
  name: SoftwareOne Items API
  slug: softwareone-items-api
- baseURL: https://api.platform.softwareone.com
  baseurl_source: declared
  description: Marketplace listings
  name: SoftwareOne Listings API
  slug: softwareone-listings-api
- baseURL: https://api.platform.softwareone.com
  baseurl_source: declared
  description: Product media assets
  name: SoftwareOne Media API
  slug: softwareone-media-api
- baseURL: https://api.platform.softwareone.com
  baseurl_source: declared
  description: Product configuration parameters
  name: SoftwareOne Parameters API
  slug: softwareone-parameters-api
- baseURL: https://api.platform.softwareone.com
  baseurl_source: declared
  description: Catalog product lifecycle management
  name: SoftwareOne Products API
  slug: softwareone-products-api
artifact_total: 25
collections:
- collection_type: open
  name: SoftwareOne Marketplace Platform Items API
  slug: open-softwareone-items-api
- collection_type: open
  name: SoftwareOne Marketplace Platform Listings API
  slug: open-softwareone-listings-api
- collection_type: open
  name: SoftwareOne Marketplace Platform Media API
  slug: open-softwareone-media-api
- collection_type: open
  name: SoftwareOne Marketplace Platform Parameters API
  slug: open-softwareone-parameters-api
- collection_type: open
  name: SoftwareOne Marketplace Platform Products API
  slug: open-softwareone-products-api
common:
- group: other
  href: https://artifacts.apis.io/softwareone/capabilities/softwareone-capability-edges.yml
  title: SoftwareOne Business Capability Map
  type: CapabilityMap
  url: capabilities/softwareone-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/softwareone/plans/softwareone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/softwareone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/softwareone/rate-limits/softwareone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/softwareone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/softwareone/finops/softwareone-finops.yml
  title: ''
  type: FinOps
  url: finops/softwareone-finops.yml
- group: auth
  href: https://artifacts.apis.io/softwareone/security/softwareone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softwareone-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/softwareone-platform
- group: company
  title: SoftwareOne Website
  type: Website
  url: https://www.softwareone.com/
- group: docs
  title: Platform API Documentation
  type: Documentation
  url: https://docs.platform.softwareone.com/
- group: docs
  title: Solutions Overview
  type: Documentation
  url: https://www.softwareone.com/en/solutions
- group: company
  title: Partner Program
  type: Partners
  url: https://www.softwareone.com/en/partners
- group: company
  title: SoftwareOne Blog
  type: Blog
  url: https://www.softwareone.com/en/blog
- group: company
  title: SoftwareOne on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/softwareone
- group: other
  title: SoftwareOne on X
  type: X
  url: https://twitter.com/SoftwareOne
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.platform.softwareone.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/softwareone-platform/mpt-extension-skills
created: '2025-02-17'
description: SoftwareOne is a global software and cloud solutions provider that helps organizations acquire, manage, and optimize their technology investments. The SoftwareOne Marketplace Platform is a comprehensive digital marketplace connecting vendors and clients, enabling software procurement, license management, cloud spend optimization, and partner ecosystem integration. The platform exposes REST APIs for clients and partners to automate software purchasing, subscription management, reporting, and catalog operations.
examples:
- key_count: 10
  name: SoftwareOne Order Example
  slug: softwareone-order-example
- key_count: 13
  name: SoftwareOne Subscription Example
  slug: softwareone-subscription-example
finops:
- has_sources: false
  method: generated
  name: SoftwareOne Finops
  primary_unit: request
  service_category: API
  slug: softwareone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/softwareone.png
json_schemas:
- name: Order
  property_count: 10
  slug: softwareone-order
- name: Subscription
  property_count: 13
  slug: softwareone-subscription
json_structures:
- name: SoftwareOne Order Structure
  property_count: 0
  slug: softwareone-order-structure
jsonld:
- class_count: 30
  name: Softwareone Context
  property_count: 5
  slug: softwareone-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.platform.softwareone.com over HTTP.
  name: SoftwareOne MCP Server
  slug: softwareone
modified: '2026-05-02'
name: SoftwareOne
nav: Providers
network: true
overview: 'SoftwareOne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Items API, Listings API, Media API, and 5 more. Tagged areas include Marketplace, Software Procurement, Cloud Management, License Management, and Software-as-a-Service.


  The SoftwareOne catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoftwareOne''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: SoftwareOne Plans Pricing
  plan_count: 3
  slug: softwareone-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: SoftwareOne Rate Limits
  slug: softwareone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SoftwareOne — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: softwareone-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.4
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 61.0
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 28.4
  provenance:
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/softwareone/softwareone-2026-06-20T194144.png
security:
- kind: domain-security
  name: SoftwareOne Domain Security
  slug: softwareone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: softwareone
tags:
- Marketplace
- Software Procurement
- Cloud Management
- License Management
- Software-as-a-Service
website: https://www.softwareone.com/
---
