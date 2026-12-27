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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Medicalsource e-commerce platform (Shopify-based)
  name: Medicalsource API
  slug: medicalsource-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/medicalsource/llms/medicalsource-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medicalsource-llms.txt
- group: agent
  href: https://artifacts.apis.io/medicalsource/well-known/medicalsource-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medicalsource-well-known.yml
- group: other
  href: https://artifacts.apis.io/medicalsource/hosts/medicalsource-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medicalsource-hosts.yml
- group: other
  href: https://artifacts.apis.io/medicalsource/vendors/medicalsource-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medicalsource-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medicalsource.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medicalsource.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://medicalsource.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://medicalsource.com/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://medicalsource.com/blogs/guides
- group: auth
  href: https://artifacts.apis.io/medicalsource/security/medicalsource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medicalsource-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medicalsource.com
coverage:
  checked: '2026-12-15'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://medicalsource.com/blogs/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Medicalsource is a healthcare product distributor with offices in Long Island, NY; Miami, FL; and New Delhi, India. They connect quality medical supplies to caregivers, offering a wide range of products such as daily living aids, therapy equipment, and diagnostic tools, while emphasizing affordability, transparency, and customer service.
image: https://cdn.shopify.com/s/files/1/0516/6969/6695/files/Medical_Source_Logo_png_659c86a0-a82a-4cb4-afaa-5d0e735fb9de.png?v=1626212363
layout: provider
modified: '2026-12-15'
name: Medicalsource
nav: Providers
network: true
overview: 'Medicalsource is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Supplies, Distribution, and E-Commerce.


  Medicalsource''s developer surface includes documentation and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 14.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Medicalsource Domain Security
  slug: medicalsource-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medicalsource
tags:
- Company
- Healthcare
- Medical Supplies
- Distribution
- E-Commerce
website: https://medicalsource.com
---
