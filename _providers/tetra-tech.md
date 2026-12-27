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
api_count: 5
apis:
- description: Cosmos is Tetra Tech's mobile data collection platform designed for field data capture, project management, and reporting. The Cosmos API and webhook system enables integration with third-party enterp
  name: Cosmos Mobile Data Platform API
  slug: cosmos-mobile-data-platform-api
- description: The Data Discovery Tool (DDT) is an open-source environmental data analysis platform developed by Tetra Tech in partnership with USEPA. It provides data query, analysis, and visualization capabilities
  name: Tetra Tech Data Discovery Tool API
  slug: tetra-tech-data-discovery-tool-api
- description: 'baytrends is an open-source R package developed by Tetra Tech for evaluating long-term trends in Chesapeake Bay and similar water bodies using Generalized Additive Modeling (GAM). The package exposes '
  name: baytrends Water Quality Trend API
  slug: baytrends-water-quality-trend-api
- description: The Tetra Tech Delta digital solutions portfolio delivers enterprise data management and analytics capabilities for industrial clients. Services include historian development, automated reporting, ent
  name: Tetra Tech Delta Data Management Services
  slug: tetra-tech-delta-data-management-services
- description: 'WaterNet is Tetra Tech''s SaaS water network management solution for utilities. It provides data-driven insights for water infrastructure management, enabling utilities to monitor network performance, '
  name: WaterNet Water Network Management API
  slug: waternet-water-network-management-api
artifact_total: 17
common:
- group: design
  href: https://artifacts.apis.io/tetra-tech/rules/tetra-tech-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tetra-tech-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tetra-tech/json-ld/tetra-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tetra-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/tetra-tech/vocabulary/tetra-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tetra-tech-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/tetra-tech/hosts/tetra-tech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tetra-tech-hosts.yml
- group: build
  href: https://artifacts.apis.io/tetra-tech/integrations/tetra-tech-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tetra-tech-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tetra-tech/vendors/tetra-tech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tetra-tech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tetratech.com/policies/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://www.tetratech.com/about/business-partners-and-suppliers/register-as-a-supplier/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tetratech.com/policies/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tetratech.com/news/safety-month-leading-with-safety/
- group: commercial
  href: https://artifacts.apis.io/tetra-tech/plans/tetra-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tetra-tech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tetra-tech/rate-limits/tetra-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tetra-tech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tetra-tech/finops/tetra-tech-finops.yml
  title: ''
  type: FinOps
  url: finops/tetra-tech-finops.yml
- group: auth
  href: https://artifacts.apis.io/tetra-tech/security/tetra-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tetra-tech-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tetratech.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.tetratech.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/tetratech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tetra-tech
created: '2026-05-03'
description: Tetra Tech is an American consulting and engineering services firm headquartered in Pasadena, California. Founded in 1966, it provides consulting, engineering, program management, and construction management services across water, environment, infrastructure, resource management, energy, and international development. With 30,000 employees across 550 offices worldwide, Tetra Tech delivers data-driven digital solutions under the Tetra Tech Delta brand, encompassing advanced data analytics, artificial intelligence, process automation, and cloud integration. Key digital offerings include the Cosmos mobile data collection platform, WaterNet SaaS for water network management, and environmental data management tools. The company's GitHub organization (tetratech) hosts open-source environmental and water quality analysis tools.
examples:
- key_count: 12
  name: Tetra Tech Project Example
  slug: tetra-tech-project-example
- key_count: 11
  name: Tetra Tech Water Quality Sample Example
  slug: tetra-tech-water-quality-sample-example
finops:
- has_sources: false
  method: generated
  name: Tetra Tech Finops
  primary_unit: request
  service_category: API
  slug: tetra-tech-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tetra-tech.png
json_schemas:
- name: Tetra Tech Project
  property_count: 12
  slug: tetra-tech-project
- name: Water Quality Sample
  property_count: 11
  slug: tetra-tech-water-quality
json_structures:
- name: Tetra Tech Project Structure
  property_count: 0
  slug: tetra-tech-project-structure
- name: Tetra Tech Water Quality Structure
  property_count: 0
  slug: tetra-tech-water-quality-structure
jsonld:
- class_count: 19
  name: Tetra Tech Context
  property_count: 11
  slug: tetra-tech-context
layout: provider
modified: '2026-05-03'
name: Tetra Tech
nav: Providers
network: true
overview: 'Tetra Tech is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Consulting, Data Management, Engineering, and Environment.


  The Tetra Tech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tetra Tech''s developer surface includes signup flow, engineering blog, and 16 more developer resources.'
plans:
- name: Tetra Tech Plans Pricing
  plan_count: 3
  slug: tetra-tech-plans-pricing
press:
- date: ''
  title: Tetra Tech - Global provider of high-end consulting and ...
  url: https://www.tetratech.com/
- date: ''
  title: Tetra Tech Acquires Halvik Corp - TTEK
  url: https://www.stocktitan.net/news/TTEK/tetra-tech-acquires-halvik-uyvqhakxk9au.html
- date: ''
  title: Tetra Tech
  url: https://www.facebook.com/tetratech/posts/tetra-tech-is-pleased-to-welcome-technology-and-digital-transformation-services-/1341931397977455/
- date: ''
  title: Tetra Tech has been awarded an expanded One ...
  url: https://www.instagram.com/p/DIMVWM5S37u/
- date: ''
  title: Tetra Tech acquires Halvik to expand data analytics and AI ...
  url: https://ng.investing.com/news/company-news/tetra-tech-acquires-halvik-to-expand-data-analytics-and-ai-services-93CH-2301323
random_paper: 9
rate_limits:
- limit_count: 5
  name: Tetra Tech Rate Limits
  slug: tetra-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tetra Tech — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tetra-tech-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 22.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.9
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tetra-tech/tetra-tech-2026-06-20T195157.png
security:
- kind: domain-security
  name: Tetra Tech Domain Security
  slug: tetra-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tetra-tech
tags:
- Analytics
- Consulting
- Data Management
- Engineering
- Environment
- Infrastructure
- Water
- Fortune 1000
website: https://www.tetratech.com/
---
