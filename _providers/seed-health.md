---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/seed-health/plans/seed-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seed-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seed-health/rate-limits/seed-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seed-health-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://seed.com/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://seed.com/feed/
- group: auth
  href: https://artifacts.apis.io/seed-health/security/seed-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seed-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seed.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.seed.com/en-US
- group: operate
  title: ''
  type: Support
  url: https://help.seed.com/en-US/contact
- group: company
  title: ''
  type: Blog
  url: https://seed.com/cultured
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seed-health
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seed.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seed.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/seed-health/llms/seed-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seed-health-llms.txt
- group: other
  href: https://artifacts.apis.io/seed-health/well-known/seed-health-well-known.yml
  title: ''
  type: ContentSignal
  url: well-known/seed-health-well-known.yml
- group: build
  href: https://artifacts.apis.io/seed-health/packages/seed-health-packages.yml
  title: ''
  type: Packages
  url: packages/seed-health-packages.yml
- group: design
  href: https://artifacts.apis.io/seed-health/conformance/seed-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seed-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/seed-health/terms/seed-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seed-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seed-health/privacy/seed-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seed-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seed-health/eligibility/seed-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seed-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/seed-health/ai-preferences/seed-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seed-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seed-health/data-license/seed-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seed-health-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Seed Health is a direct-to-consumer microbiome supplements brand that ships software only as its own storefront: there is no developer.seed.com (DNS does not resolve), no API reference anywhere on seed.com or help.seed.com, and its one first-party API host, api.seed.com, is the storefront backend that seed.com/robots.txt explicitly closes to crawlers with "Disallow: /api/*"; its only public npm package is a Figma design-token library, and its Practitioner Program integrates through Fullscript and email rather than any programmatic surface.'
  evidence:
  - status: 0
    url: https://developer.seed.com
  - status: 200
    url: https://seed.com/robots.txt
  - status: 404
    url: https://seed.com/.well-known/api-catalog
  - status: 404
    url: https://seed.com/.well-known/agent-card.json
  - status: 200
    url: https://help.seed.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Seed Health is a microbiome science company founded in 2017 by Ara Katz and Raja Dhir, headquartered in Los Angeles County, California. It develops and sells clinically studied probiotic, prebiotic and synbiotic consumer products — most notably the DS-01 Daily Synbiotic, the PDS-08 Pediatric Daily Synbiotic and the VS-01 Vaginal Synbiotic — direct to consumers via a subscription commerce site at seed.com, alongside SeedLabs, its environmental and applied-microbiology research arm. Seed publishes a substantial public science, editorial (Cultured) and help-center surface, and maintains a small public GitHub organization, but it operates no public developer program: there is no developer portal, no published API reference, no OpenAPI, GraphQL, AsyncAPI or MCP contract, and its internal storefront API paths are explicitly disallowed in robots.txt. Its practitioner program is fulfilled through Fullscript and email rather than through any integration surface.'
image: https://avatars.githubusercontent.com/u/63071534?v=4
layout: provider
modified: '2026-10-06'
name: Seed Health
nav: Providers
network: true
overview: 'Seed Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Consumer Products, Life Sciences, and Microbiome.


  Seed Health''s developer surface includes engineering blog, support, and 19 more developer resources.'
plans:
- name: Seed Health Plans Pricing
  plan_count: 0
  slug: seed-health-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Seed Health Rate Limits
  slug: seed-health-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seed-health/seed-health-2026-09-02T154733.png
security:
- kind: domain-security
  name: Seed Health Domain Security
  slug: seed-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seed-health
tags:
- Company
- Health
- Consumer Products
- Life Sciences
- Microbiome
- Probiotics
- Nutrition
- Subscription Commerce
- Direct to Consumer
- Biotechnology
website: https://seed.com/
---
