---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 2 published API entries'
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
api_count: 3
apis:
- description: 'The SoftwareSuggest software catalog is a browsable and searchable index of over 50,000 B2B software products across 800+ categories. Users can filter by category, features, pricing model, deployment '
  name: SoftwareSuggest Software Catalog
  provenance: unpublished
  slug: software-catalog
- description: The SoftwareSuggest affiliate program is a CPL (cost-per-lead) based partner program where affiliates earn commissions by driving verified leads to the platform. Affiliates place tracking links or ban
  name: SoftwareSuggest Affiliate Program
  slug: affiliate-program
- description: SoftwareSuggest appears on the Datarade data marketplace as a business data provider offering software market intelligence, product reviews, and B2B software adoption data. Organizations can contact S
  name: SoftwareSuggest Data Products
  slug: data-marketplace
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/softwaresuggest/plans/softwaresuggest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/softwaresuggest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/softwaresuggest/rate-limits/softwaresuggest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/softwaresuggest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/softwaresuggest/finops/softwaresuggest-finops.yml
  title: ''
  type: FinOps
  url: finops/softwaresuggest-finops.yml
- group: auth
  href: https://artifacts.apis.io/softwaresuggest/security/softwaresuggest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softwaresuggest-domain-security.yml
- group: company
  title: SoftwareSuggest Website
  type: Website
  url: https://www.softwaresuggest.com/
- group: docs
  title: All Software Categories
  type: Documentation
  url: https://www.softwaresuggest.com/all-categories
- group: docs
  title: Vendor Listing
  type: Documentation
  url: https://www.softwaresuggest.com/vendors
- group: docs
  title: Vendor Guidelines
  type: Documentation
  url: https://www.softwaresuggest.com/vendors/guidelines
- group: start
  title: Vendor Portal Login
  type: Portal
  url: https://www.softwaresuggest.com/vendorsportal/index.php?r=site/login
- group: other
  title: Affiliate Program
  type: Affiliate
  url: https://www.softwaresuggest.com/affiliates
- group: company
  title: SoftwareSuggest Blog
  type: Blog
  url: https://www.softwaresuggest.com/blog/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.softwaresuggest.com/tos
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.softwaresuggest.com/privacy
- group: other
  title: SoftwareSuggest on X
  type: X
  url: https://x.com/softwaresuggest
- group: company
  title: SoftwareSuggest on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/softwaresuggest
- group: company
  title: SoftwareSuggest on Facebook
  type: Facebook
  url: https://www.facebook.com/SoftwareSuggest/
- group: other
  href: https://artifacts.apis.io/softwaresuggest/privacy/softwaresuggest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/softwaresuggest-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/softwaresuggest/terms/softwaresuggest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/softwaresuggest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/softwaresuggest/eligibility/softwaresuggest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/softwaresuggest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/softwaresuggest/ai-preferences/softwaresuggest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/softwaresuggest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/softwaresuggest/data-license/softwaresuggest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/softwaresuggest-data-license.yml
created: '2025-01-01'
description: SoftwareSuggest is a business software discovery and recommendation platform that helps organizations find, compare, and select the right software solutions for their needs. Founded in 2014 by AppItSimple Infotek Pvt. Ltd. and headquartered in Ahmedabad, India, the platform covers over 800 software categories, lists more than 50,000 software products, and hosts over 40,000 verified user reviews. The platform serves both software buyers looking to evaluate and purchase solutions and software vendors seeking qualified leads and market visibility. SoftwareSuggest does not currently publish a public developer API but operates as a data provider via marketplaces such as Datarade for business data products.
examples:
- key_count: 17
  name: SoftwareSuggest Product Listing Example
  slug: softwaresuggest-product-listing-example
- key_count: 14
  name: SoftwareSuggest Review Example
  slug: softwaresuggest-review-example
finops:
- has_sources: false
  method: generated
  name: SoftwareSuggest Finops
  primary_unit: request
  service_category: API
  slug: softwaresuggest-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/softwaresuggest.png
json_schemas:
- name: Product Listing
  property_count: 17
  slug: softwaresuggest-product-listing
- name: User Review
  property_count: 14
  slug: softwaresuggest-review
json_structures:
- name: SoftwareSuggest Product Listing Structure
  property_count: 0
  slug: softwaresuggest-product-listing-structure
jsonld:
- class_count: 36
  name: Softwaresuggest Context
  property_count: 4
  slug: softwaresuggest-context
layout: provider
modified: '2026-07-25'
name: SoftwareSuggest
nav: Providers
network: true
overview: 'SoftwareSuggest is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Software Discovery, Business Software, Software-as-a-Service, Software Reviews, and B2B.


  The SoftwareSuggest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoftwareSuggest''s developer surface includes documentation, developer portal, engineering blog, and 18 more developer resources.'
plans:
- name: SoftwareSuggest Plans Pricing
  plan_count: 3
  slug: softwaresuggest-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: SoftwareSuggest Rate Limits
  slug: softwaresuggest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SoftwareSuggest — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: softwaresuggest-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 23.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 23.1
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/softwaresuggest/softwaresuggest-2026-10-11T192605.png
security:
- kind: domain-security
  name: SoftwareSuggest Domain Security
  slug: softwaresuggest-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: softwaresuggest
tags:
- Software Discovery
- Business Software
- Software-as-a-Service
- Software Reviews
- B2B
website: https://www.softwaresuggest.com/
---
