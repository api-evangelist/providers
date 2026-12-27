---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.jhilburn.com/feed
- group: company
  title: ''
  type: Website
  url: https://jhilburn.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jhilburn.com/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jhilburn.com/privacypolicy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JHilburn
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/j-hilburn
- group: auth
  href: https://artifacts.apis.io/j-hilburn/security/j-hilburn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/j-hilburn-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/j-hilburn/llms/j-hilburn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/j-hilburn-llms.txt
- group: commercial
  href: https://artifacts.apis.io/j-hilburn/terms/j-hilburn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/j-hilburn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/j-hilburn/privacy/j-hilburn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/j-hilburn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/j-hilburn/eligibility/j-hilburn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/j-hilburn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/j-hilburn/data-license/j-hilburn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/j-hilburn-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: J.Hilburn sells custom clothing and ships only end-user software (two iOS stylist apps and a web storefront); its own robots.txt discloses private /clientapi/ and *.asmx endpoints behind a live IIS/ASP.NET origin at api.jhilburn.com, but there is no developer portal, no API reference and no machine-readable description anywhere on its public surface.
  evidence:
  - status: 200
    url: https://jhilburn.com/robots.txt
  - status: 403
    url: https://api.jhilburn.com/
  - status: 404
    url: https://api.jhilburn.com/swagger/v1/swagger.json
  - status: 404
    url: https://jhilburn.com/.well-known/api-catalog
  - status: 404
    url: https://jhilburn.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'J.Hilburn is a Dallas, Texas based direct-to-consumer custom menswear brand founded in 2007. It designs and sells made-to-measure suits, shirts, trousers, polos and outerwear through a network of roughly 1,000 independent personal stylists and a small number of studio spaces rather than traditional retail stores. Its public technology surface is consumer- and stylist-facing rather than developer-facing: a catalog and checkout storefront at jhilburn.com, a stylist recruiting and training site at stylist.jhilburn.com, and two iOS applications, J.Hilburn Stylist and J.Hilburn VMA (Virtual Measuring App). J.Hilburn publishes no developer portal, no API reference and no machine-readable API description; the only API surfaces evident from the public web are private, undocumented internal endpoints that the company''s own robots.txt disallows crawlers from reaching.'
image: https://avatars.githubusercontent.com/u/1018061?v=4
layout: provider
modified: '2026-10-06'
name: J Hilburn
nav: Providers
network: true
overview: J Hilburn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Apparel, Fashion, and E-Commerce.
random_paper: 27
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/j-hilburn/j-hilburn-2026-09-02T145928.png
security:
- kind: domain-security
  name: J Hilburn Domain Security
  slug: j-hilburn-domain-security
  summary_line: TLSv1.3 · DMARC
slug: j-hilburn
tags:
- Company
- Retail
- Apparel
- Fashion
- E-Commerce
- Direct to Consumer
- Menswear
- Custom Clothing
website: https://jhilburn.com
---
