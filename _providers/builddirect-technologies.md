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
- description: BuildDirect provides an online marketplace for flooring products. The API surface is not publicly documented; only a GraphQL endpoint was discovered but appears to belong to the underlying Shopify pla
  name: BuildDirect API
  slug: builddirect-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/builddirect-technologies/llms/builddirect-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/builddirect-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/builddirect-technologies/well-known/builddirect-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/builddirect-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/builddirect-technologies/hosts/builddirect-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/builddirect-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/builddirect-technologies/vendors/builddirect-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/builddirect-technologies-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.builddirect.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.builddirect.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.builddirect.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://blog.builddirect.com
- group: auth
  href: https://artifacts.apis.io/builddirect-technologies/security/builddirect-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builddirect-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.builddirect.com
- group: commercial
  href: https://artifacts.apis.io/builddirect-technologies/terms/builddirect-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/builddirect-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/builddirect-technologies/privacy/builddirect-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/builddirect-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/builddirect-technologies/eligibility/builddirect-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/builddirect-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/builddirect-technologies/ai-preferences/builddirect-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/builddirect-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/builddirect-technologies/data-license/builddirect-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/builddirect-technologies-data-license.yml
created: '2026-10-06'
description: BuildDirect is an online marketplace specializing in flooring products, offering a wide selection of hardwood, laminate, vinyl, and tile flooring for both residential and commercial projects. The platform provides expert guidance, detailed product information, and a streamlined purchasing experience, enabling customers to browse, compare, and order flooring materials directly online with delivery options across North America. BuildDirect aims to simplify the flooring buying process through competitive pricing, extensive inventory, and dedicated customer support.
image: https://www.builddirect.com/cdn/shop/files/builddirect-og-image.jpg?v=1690822919&width=1200
layout: provider
modified: '2026-10-06'
name: BuildDirect
nav: Providers
network: true
overview: 'BuildDirect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Flooring, Home Improvement, Building Materials, and Trade Services.


  BuildDirect''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/builddirect-technologies/builddirect-technologies-2026-11-03T122738.png
security:
- kind: domain-security
  name: BuildDirect Domain Security
  slug: builddirect-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: builddirect-technologies
tags:
- Flooring
- Home Improvement
- Building Materials
- Trade Services
website: https://www.builddirect.com
---
