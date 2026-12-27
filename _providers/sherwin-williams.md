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
api_count: 2
apis:
- description: The Sherwin-Williams Supplier API enables B2B partners to integrate supply chain workflows, manage purchase orders, submit invoices, and exchange product and inventory data with Sherwin-Williams enter
  name: Sherwin-Williams Supplier API
  slug: sherwin-williams-supplier-api
- description: Sherwin-Williams EDI integration capabilities enable trading partners to exchange electronic data interchange (EDI) documents including purchase orders, invoices, advance ship notices, and inventory f
  name: Sherwin-Williams EDI Integration
  slug: sherwin-williams-edi-integration
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/sherwin-williams/plans/sherwin-williams-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sherwin-williams-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sherwin-williams/rate-limits/sherwin-williams-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sherwin-williams-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sherwin-williams/finops/sherwin-williams-finops.yml
  title: ''
  type: FinOps
  url: finops/sherwin-williams-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.sherwin-williams.com/feed/
- group: auth
  href: https://artifacts.apis.io/sherwin-williams/security/sherwin-williams-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sherwin-williams-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sherwin-williams
- group: start
  title: ''
  type: Supplier Portal
  url: https://suppliers.sherwin-williams.com/
- group: company
  title: ''
  type: Partner Program
  url: https://www.sherwin-williams.com/home-builders/services/paint-technology-and-application
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sherwin-williams.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sherwin-williams.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sherwin-williams-co
- group: company
  title: ''
  type: Website
  url: https://www.sherwin-williams.com
created: '2025-03-01'
description: The Sherwin-Williams Company is a global leader in the paint and coatings industry, offering products for consumers, contractors, industrial clients, and commercial builders. Sherwin-Williams provides B2B API and EDI integration capabilities for suppliers and trading partners to connect with their enterprise supply chain and retail operations.
examples:
- key_count: 3
  name: Sherwin-Williams Supplier Order Example
  slug: sherwin-williams-supplier-order-example
finops:
- has_sources: true
  method: generated
  name: Sherwin-Williams Finops
  primary_unit: ''
  service_category: B2B Supply Chain
  slug: sherwin-williams-finops
  template: false
image: https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/Sherwin-Williams_logo.svg/2560px-Sherwin-Williams_logo.svg.png
json_schemas:
- name: Sherwin-Williams Paint Product
  property_count: 22
  slug: sherwin-williams-product
- name: Sherwin-Williams Supplier
  property_count: 15
  slug: sherwin-williams-supplier
json_structures:
- name: Sherwin-Williams Product Structure
  property_count: 0
  slug: sherwin-williams-product-structure
jsonld:
- class_count: 39
  name: Sherwin Williams Context
  property_count: 6
  slug: sherwin-williams-context
layout: provider
modified: '2026-10-06'
name: Sherwin-Williams
nav: Providers
network: true
overview: 'Sherwin-Williams is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Construction, Fortune 500, Paints, and Retail.


  The Sherwin-Williams catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
plans:
- name: Sherwin-Williams Plans Pricing
  plan_count: 1
  slug: sherwin-williams-plans-pricing
press:
- date: ''
  title: 'Shermin-Williams'' AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/shermin-williams-ai-strategy-analysis-of-dominance-in-coatings/
- date: ''
  title: Sherwin-Williams Launches App Powered by AI Technology
  url: https://www.pcimag.com/articles/112388-sherwin-williams-launches-app-powered-by-ai-technology
- date: ''
  title: The Power of AI in Interior Design | Episode 7
  url: https://www.sherwin-williams.com/en-us/color/colormixology/the-power-of-ai-in-interior-design
- date: ''
  title: Logistics pressures intensify. Sherwin-Williams improved ...
  url: https://www.facebook.com/internationalfinancemagazine/posts/logistics-pressures-intensify-sherwin-williams-improved-freight-efficiency-11-wi/1597361705729653/
- date: ''
  title: Sherwin-Williams Positions Itself as the One Partner for ...
  url: https://www.prnewswire.com/news-releases/sherwin-williams-positions-itself-as-the-one-partner-for-data-center-construction-302764452.html
random_paper: 39
rate_limits:
- limit_count: 1
  name: Sherwin-Williams Rate Limits
  slug: sherwin-williams-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sherwin-Williams — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sherwin-williams-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Sherwin-Williams API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: sherwin-williams-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 27.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 23.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sherwin-williams/sherwin-williams-2026-06-20T193801.png
security:
- kind: domain-security
  name: Sherwin-Williams Domain Security
  slug: sherwin-williams-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sherwin-williams
tags:
- B2B
- Construction
- Fortune 500
- Paints
- Retail
- Supply Chain
website: https://www.sherwin-williams.com
---
