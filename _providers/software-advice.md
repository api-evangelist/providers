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
- description: Software Advice provides software review data, ratings, and recommendations through their platform. As a Gartner subsidiary, Software Advice aggregates user reviews and expert analysis across 300+ sof
  name: Software Advice Reviews API
  slug: software-reviews-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/software-advice/plans/software-advice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/software-advice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/software-advice/rate-limits/software-advice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/software-advice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/software-advice/finops/software-advice-finops.yml
  title: ''
  type: FinOps
  url: finops/software-advice-finops.yml
- group: auth
  href: https://artifacts.apis.io/software-advice/security/software-advice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/software-advice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/software-advice/security/software-advice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/software-advice-domain-security.yml
- group: company
  title: Software Advice Website
  type: Website
  url: https://www.softwareadvice.com/
- group: company
  title: About Us
  type: About
  url: https://www.softwareadvice.com/about-us/
- group: operate
  title: Contact
  type: Contact
  url: https://www.softwareadvice.com/contact/
- group: other
  title: Vendor Listing
  type: VendorListing
  url: https://www.softwareadvice.com/vendors/
- group: operate
  title: Vendor Listing FAQ
  type: FAQ
  url: https://www.softwareadvice.com/vendor-listing-faq/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.softwareadvice.com/legal-page/privacy/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.softwareadvice.com/general-user-terms
- group: company
  title: Blog
  type: Blog
  url: https://www.softwareadvice.com/blog/
- group: other
  title: Software Advice on X
  type: X
  url: https://twitter.com/SoftwareAdvice
- group: company
  title: Software Advice on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/software-advice
- group: company
  title: Software Advice on Facebook
  type: Facebook
  url: https://www.facebook.com/softwareadvice
- group: learn
  title: Software Advice on YouTube
  type: YouTube
  url: https://www.youtube.com/user/SoftwareAdvice
- group: build
  title: Software Advice GitHub
  type: GitHubRepository
  url: https://github.com/api-evangelist/software-advice
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/software-advice/refs/heads/main/json-ld/software-advice-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/software-advice/refs/heads/main/vocabulary/software-advice-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/software-advice/terms/software-advice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/software-advice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/software-advice/privacy/software-advice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/software-advice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/software-advice/eligibility/software-advice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/software-advice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/software-advice/ai-preferences/software-advice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/software-advice-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/software-advice/data-license/software-advice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/software-advice-data-license.yml
created: '2026-03-24'
description: Software Advice is a free online service that helps businesses navigate the software buying process by providing software reviews, comparisons, and personalized recommendations. As a Gartner subsidiary founded in 1999, Software Advice covers over 300 software market categories with user reviews, ratings, and expert advisory services to help buyers find the best software solutions for their needs.
examples:
- key_count: 3
  name: Software Advice Review Example
  slug: software-advice-review-example
finops:
- has_sources: false
  method: generated
  name: Software Advice Finops
  primary_unit: request
  service_category: API
  slug: software-advice-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/software-advice.png
json_schemas:
- name: Software Advice Review
  property_count: 12
  slug: software-advice-review
json_structures:
- name: Software Advice Review Structure
  property_count: 0
  slug: software-advice-review-structure
jsonld:
- class_count: 0
  name: Software Advice Context
  property_count: 19
  slug: software-advice-context
layout: provider
modified: '2026-05-02'
name: Software Advice
nav: Providers
network: true
overview: 'Software Advice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Software Recommendations, Software Reviews, Analytics, and Gartner.


  The Software Advice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Software Advice''s developer surface includes FAQ, engineering blog, YouTube channel, and 22 more developer resources.'
plans:
- name: Software Advice Plans Pricing
  plan_count: 3
  slug: software-advice-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Software Advice Rate Limits
  slug: software-advice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Software Advice — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: software-advice-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 25.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.7
    catalog_earned_first_party: 0.0
    catalog_gap: 63.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 21.3
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 21.4
  previous_composite: 27.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/software-advice/software-advice-2026-10-11T194015.png
security:
- kind: domain-security
  name: Software Advice Domain Security
  slug: software-advice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Software Advice Vulnerability Disclosure
  slug: software-advice-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: software-advice
tags:
- B2B
- Software Recommendations
- Software Reviews
- Analytics
- Gartner
website: https://www.softwareadvice.com/
---
