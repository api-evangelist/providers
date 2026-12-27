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
  band: human-only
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Resilinc REST API provides programmatic access to supply chain risk data including supplier information, disruption events, risk assessments, and mitigation planning data. The API enables integrat
  name: Resilinc API
  slug: resilinc
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/resilinc/plans/resilinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resilinc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/resilinc/rate-limits/resilinc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resilinc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/resilinc/finops/resilinc-finops.yml
  title: ''
  type: FinOps
  url: finops/resilinc-finops.yml
- group: auth
  href: https://artifacts.apis.io/resilinc/security/resilinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resilinc-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resilinc-corp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/resilinc
- group: company
  title: ''
  type: Website
  url: https://resilinc.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://resilinc.ai/solutions/developer-api/
- group: company
  title: ''
  type: About
  url: https://resilinc.ai/about/
- group: other
  title: ''
  type: Products
  url: https://resilinc.ai/products/agentic-supply-chain-risk-management/
- group: other
  title: ''
  type: SupplyChainRisk
  url: https://resilinc.ai/solutions/supply-chain-risk-management/
- group: auth
  title: ''
  type: Compliance
  url: https://resilinc.ai/solutions/supply-chain-compliance/
- group: company
  title: ''
  type: Blog
  url: https://resilinc.ai/blog/
- group: other
  title: ''
  type: AzureMarketplace
  url: https://azuremarketplace.microsoft.com/en-us/marketplace/apps/resilinc.resilinc_ai
- group: build
  title: ''
  type: SnowflakeIntegration
  url: https://resilinc.ai/blog/resilincs-agentic-ai-supply-chain-risk-platform-now-available-on-microsoft-azure-marketplace/
- group: build
  title: ''
  type: ParabolaIntegration
  url: https://parabola.io/parabolas-apis/parabolas-resilinc-api
- group: build
  title: ''
  type: Integrations
  url: https://resilinc.ai/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://resilinc.ai/llms.txt
created: '2025-03-01'
description: Resilinc is a cloud/SaaS-based supply chain risk management platform that provides REST APIs for accessing supply chain data, disruption events, supplier risk assessments, and mitigation planning. The platform offers real-time visibility into global supply chain disruptions, AI-powered risk analysis, and integrations with ERP systems, Snowflake, and Microsoft Azure. Resilinc serves enterprise customers with agentic AI capabilities for autonomous supply chain resilience.
examples:
- key_count: 3
  name: Resilinc Disruption Event Example
  slug: resilinc-disruption-event-example
finops:
- has_sources: false
  method: generated
  name: Resilinc Finops
  primary_unit: request
  service_category: API
  slug: resilinc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resilinc.png
json_schemas:
- name: Resilinc Disruption Event
  property_count: 13
  slug: resilinc-disruption-event
- name: Resilinc Supplier
  property_count: 13
  slug: resilinc-supplier
json_structures:
- name: Resilinc Supplier Structure
  property_count: 0
  slug: resilinc-supplier-structure
jsonld:
- class_count: 14
  name: Resilinc Context
  property_count: 0
  slug: resilinc-context
layout: provider
modified: '2026-05-02'
name: Resilinc
nav: Providers
network: true
overview: 'Resilinc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain, Risk Management, Supplier Intelligence, Disruption Monitoring, and Artificial Intelligence.


  The Resilinc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Resilinc''s developer surface includes documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Resilinc Plans Pricing
  plan_count: 3
  slug: resilinc-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Resilinc Rate Limits
  slug: resilinc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Resilinc — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: resilinc-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 27.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 21.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resilinc/resilinc-2026-06-20T192948.png
security:
- kind: domain-security
  name: Resilinc Domain Security
  slug: resilinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resilinc
tags:
- Supply Chain
- Risk Management
- Supplier Intelligence
- Disruption Monitoring
- Artificial Intelligence
website: https://resilinc.ai/
---
