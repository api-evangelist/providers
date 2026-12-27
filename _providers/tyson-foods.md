---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tyson Foods Agentic Access
  operation_count: 3
  slug: tyson-foods-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.tysonfoods.com
  baseurl_source: declared
  description: Order management operations
  name: Tyson Foods Orders API
  slug: tyson-foods-orders-api
- baseURL: https://api.tysonfoods.com
  baseurl_source: declared
  description: Shipment tracking operations
  name: Tyson Foods Shipments API
  slug: tyson-foods-shipments-api
artifact_total: 18
collections:
- collection_type: open
  name: Tyson Foods EDI Integration API
  slug: open-tyson-foods-edi-integration-api
- collection_type: open
  name: Tyson Foods EDI Integration Orders API
  slug: open-tyson-foods-orders-api
- collection_type: open
  name: Tyson Foods EDI Integration Orders Shipments API
  slug: open-tyson-foods-shipments-api
common:
- group: commercial
  href: https://artifacts.apis.io/tyson-foods/plans/tyson-foods-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tyson-foods-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tyson-foods/rate-limits/tyson-foods-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tyson-foods-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tyson-foods/finops/tyson-foods-finops.yml
  title: ''
  type: FinOps
  url: finops/tyson-foods-finops.yml
- group: other
  href: https://artifacts.apis.io/tyson-foods/capabilities/tyson-foods-capability-edges.yml
  title: Tyson Foods Business Capability Map
  type: CapabilityMap
  url: capabilities/tyson-foods-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tyson-foods/agentic-access/tyson-foods-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tyson-foods-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tyson-foods/security/tyson-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyson-foods-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tyson-foods
- group: company
  title: ''
  type: Website
  url: https://www.tysonfoods.com
- group: other
  title: ''
  type: Business Solutions
  url: https://www.tysonfoods.com/business-solutions
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.tysonfoods.com
- group: other
  title: ''
  type: Sustainability
  url: https://www.tysonfoods.com/sustainability
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tysonfoods.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tysonfoods.com/legal/privacy-policy
- group: design
  href: https://artifacts.apis.io/tyson-foods/json-ld/tyson-foods-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tyson-foods-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tyson-foods/json-schema/tyson-foods-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tyson-foods-order-schema.json
- group: docs
  href: https://artifacts.apis.io/tyson-foods/json-schema/tyson-foods-shipment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tyson-foods-shipment-schema.json
- group: design
  href: https://artifacts.apis.io/tyson-foods/json-structure/tyson-foods-order-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tyson-foods-order-structure.json
- group: design
  href: https://artifacts.apis.io/tyson-foods/vocabulary/tyson-foods-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tyson-foods-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tyson-foods/rules/tyson-foods-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tyson-foods-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tysonfoods.com/news
- group: other
  href: https://artifacts.apis.io/tyson-foods/privacy/tyson-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tyson-foods-privacy-policy.yml
created: '2026-05-03'
description: Tyson Foods is one of the world's largest food companies and a Fortune 100 company, producing chicken, beef, pork, and prepared foods. Tyson Foods provides B2B integration capabilities for trading partners including EDI (Electronic Data Interchange) and API integrations for supply chain management, order processing, and logistics operations.
examples:
- key_count: 2
  name: Tyson Foods Get Orders Example
  slug: tyson-foods-get-orders-example
- key_count: 2
  name: Tyson Foods Get Shipments Example
  slug: tyson-foods-get-shipments-example
finops:
- has_sources: true
  method: generated
  name: Tyson Foods Finops
  primary_unit: ''
  service_category: B2B Integration
  slug: tyson-foods-finops
  template: false
image: https://www.tysonfoods.com/favicon.ico
json_schemas:
- name: Tyson Foods Order
  property_count: 7
  slug: tyson-foods-order
- name: Tyson Foods Shipment
  property_count: 9
  slug: tyson-foods-shipment
json_structures:
- name: Tyson Foods Order Structure
  property_count: 7
  slug: tyson-foods-order-structure
jsonld:
- class_count: 9
  name: Tyson Foods Context
  property_count: 11
  slug: tyson-foods-context
layout: provider
modified: '2026-05-19'
name: Tyson Foods
nav: Providers
network: true
overview: 'Tyson Foods publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Orders API and Shipments API. Tagged areas include B2B Integration, EDI, Food, Fortune 100, and Supply Chain.


  The Tyson Foods catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tyson Foods'' developer surface includes engineering blog and 20 more developer resources.'
plans:
- name: Tyson Foods Plans Pricing
  plan_count: 1
  slug: tyson-foods-plans-pricing
press:
- date: ''
  title: Tyson Food's AI-Driven Tech Helps Brands Avoid Digital ...
  url: https://www.ana.net/miccontent/show/id/cs-2024-09-mma-tyson-foods-13139
- date: ''
  title: Tyson Ventures Calls Startups to Apply for Tyson Demo ...
  url: https://www.tysonfoods.com/news/news-releases/2025/3/tyson-ventures-calls-startups-apply-tyson-demo-day-2025
- date: ''
  title: Tyson Foods elevates customer search experience with an ...
  url: https://aws.amazon.com/blogs/machine-learning/tyson-foods-elevates-customer-search-experience-with-an-ai-powered-conversational-assistant/
- date: ''
  title: Tyson Foods selects six AI startups at Demo Day event
  url: https://talkbusiness.net/2025/07/tyson-foods-selects-six-ai-startups-at-demo-day-event/
- date: ''
  title: Tyson Demo Day Showcases AI Innovations in Food ...
  url: https://www.tysonfoods.com/news/news-releases/2025/7/tyson-demo-day-showcases-ai-innovations-food-technology
random_paper: 37
rate_limits:
- limit_count: 1
  name: Tyson Foods Rate Limits
  slug: tyson-foods-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tyson Foods — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tyson-foods-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Tyson Foods API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 5
  slug: tyson-foods-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 28.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 55.5
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tyson-foods/tyson-foods-2026-06-20T195909.png
security:
- kind: domain-security
  name: Tyson Foods Domain Security
  slug: tyson-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tyson-foods
tags:
- B2B Integration
- EDI
- Food
- Fortune 100
- Supply Chain
- Food and Beverage
website: https://www.tysonfoods.com
---
