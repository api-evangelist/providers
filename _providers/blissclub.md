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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Blissclub providing query capabilities.
  name: Blissclub GraphQL API
  slug: blissclub-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/blissclub/llms/blissclub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blissclub-llms.txt
- group: agent
  href: https://artifacts.apis.io/blissclub/well-known/blissclub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blissclub-well-known.yml
- group: other
  href: https://artifacts.apis.io/blissclub/hosts/blissclub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blissclub-hosts.yml
- group: other
  href: https://artifacts.apis.io/blissclub/vendors/blissclub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blissclub-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blissclub.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blissclub.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://blissclub.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/blissclub/security/blissclub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blissclub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blissclub.com
- group: commercial
  href: https://artifacts.apis.io/blissclub/terms/blissclub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blissclub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blissclub/privacy/blissclub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blissclub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blissclub/eligibility/blissclub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blissclub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blissclub/ai-preferences/blissclub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blissclub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blissclub/data-license/blissclub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blissclub-data-license.yml
created: '2026-09-29'
description: Blissclub is an Indian functional apparel brand engineering thoughtfully designed clothing for women and men. It focuses on comfort, performance, and movement, offering a range of activewear, everyday wear, and specialty collections. The company operates an online store with a strong emphasis on customer loyalty programs and sustainable materials.
image: http://blissclub.com/cdn/shop/files/Logo.jpg?v=1652856086&width=2048
layout: provider
modified: '2026-09-29'
name: Blissclub
nav: Providers
network: true
overview: Blissclub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apparel, E-Commerce, Fashion, Activewear, and Indian.
random_paper: 3
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 13.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/blissclub/blissclub-2026-11-03T121949.png
security:
- kind: domain-security
  name: Blissclub Domain Security
  slug: blissclub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blissclub
tags:
- Apparel
- E-Commerce
- Fashion
- Activewear
- Indian
website: https://blissclub.com
---
