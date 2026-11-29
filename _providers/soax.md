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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SOAX Agentic Access
  operation_count: 10
  slug: soax-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: 'The SOAX Web Data API extracts fully rendered HTML, screenshots, XHR responses, and structured data from any public website. It handles JavaScript rendering, CAPTCHA solving, fingerprinting, headless '
  name: SOAX Web Data API
  slug: soax-web-data-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: E-commerce pricing and inventory data
  name: SOAX Ecommerce Data API
  slug: soax-ecommerce-data-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: Retrieve available cities, regions, carriers, and ISPs for proxy targeting
  name: SOAX Geo Targeting API
  slug: soax-geo-targeting-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: Manage whitelisted IP addresses for proxy authentication
  name: SOAX IP Whitelist API
  slug: soax-ip-whitelist-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: Search engine result page extraction
  name: SOAX SERP Data API
  slug: soax-serp-data-api
artifact_total: 25
collections:
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data API
  slug: open-soax-ecommerce-data-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data Geo Targeting API
  slug: open-soax-geo-targeting-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data IP Whitelist API
  slug: open-soax-ip-whitelist-api
- collection_type: open
  name: SOAX Proxy Management API
  slug: open-soax-proxy-management-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data SERP Data API
  slug: open-soax-serp-data-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data Web Data API
  slug: open-soax-web-data-api
common:
- group: commercial
  href: https://artifacts.apis.io/soax/plans/soax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soax/rate-limits/soax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soax/finops/soax-finops.yml
  title: ''
  type: FinOps
  url: finops/soax-finops.yml
- group: agent
  href: https://artifacts.apis.io/soax/agentic-access/soax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soax-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/soax/security/soax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/soax-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/soax/security/soax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soax-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/soax/authentication/soax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soax-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/soax-network
- group: company
  title: ''
  type: Website
  url: https://soax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.soax.com/
- group: operate
  title: ''
  type: Help Center
  url: https://helpcenter.soax.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://soax.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://soax.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://soax.com/blog/
- group: design
  href: https://artifacts.apis.io/soax/rules/soax-rules.yml
  title: ''
  type: SpectralRules
  url: rules/soax-rules.yml
- group: design
  href: https://artifacts.apis.io/soax/vocabulary/soax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soax-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soax/json-ld/soax-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/soax-context.jsonld
- group: build
  href: https://artifacts.apis.io/soax/examples/soax-fetch-content-example.json
  title: ''
  type: Examples
  url: examples/soax-fetch-content-example.json
- group: other
  href: https://artifacts.apis.io/soax/compliance/soax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/soax-compliance.yml
created: '2025-02-21'
description: SOAX provides enterprise-grade proxy infrastructure and web data extraction APIs for developers and data teams. With 155M+ residential IPs, 33M+ mobile IPs, and 300K+ datacenter IPs across 195+ countries, SOAX enables web scraping, CAPTCHA bypass, geo-targeted data collection, and anti-bot circumvention at scale. The Web Data API handles JavaScript rendering, session management, and headless browser automation automatically.
examples:
- key_count: 4
  name: SOAX Fetch Content Example
  slug: soax-fetch-content-example
finops:
- has_sources: true
  method: derived
  name: SOAX Finops
  primary_unit: subscription
  service_category: ''
  slug: soax-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soax.png
json_schemas:
- name: SOAX Fetch Content Request
  property_count: 4
  slug: soax-fetch-request
json_structures:
- name: SOAX Fetch Request Structure
  property_count: 0
  slug: soax-fetch-request-structure
jsonld:
- class_count: 39
  name: Soax Context
  property_count: 0
  slug: soax-context
layout: provider
modified: '2026-05-19'
name: SOAX
nav: Providers
network: true
overview: 'SOAX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Web Data API, Ecommerce Data API, Geo Targeting API, and 2 more. Tagged areas include Proxy, Web Scraping, Residential Proxies, Mobile Proxies, and Datacenter Proxies.


  The SOAX catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SOAX''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, code examples, and 13 more developer resources.'
plans:
- name: SOAX Plans Pricing
  plan_count: 6
  slug: soax-plans-pricing
- name: SOAX Price Estimates
  plan_count: 0
  slug: soax-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: SOAX Rate Limits
  slug: soax-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SOAX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: soax-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SOAX API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: soax-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.4
    catalog_earned_first_party: 12.0
    catalog_gap: 42.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 27.3
    contract_quality: 69.3
    developer_ergonomics: 28.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/soax/soax-2026-06-20T194119.png
security:
- kind: authentication
  name: SOAX Authentication
  slug: soax-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SOAX Domain Security
  slug: soax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SOAX Trust Center
  slug: soax-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: soax
tags:
- Proxy
- Web Scraping
- Residential Proxies
- Mobile Proxies
- Datacenter Proxies
- Data Extraction
- Anti-Bot Bypass
website: https://soax.com/
---
