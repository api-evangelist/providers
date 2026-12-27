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
api_count: 1
apis:
- description: API for agricultural sustainability data and integration as described on the company's resources page.
  name: Cibotechnologies API
  slug: cibotechnologies-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cibotechnologies/hosts/cibotechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cibotechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/cibotechnologies/vendors/cibotechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cibotechnologies-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cibotechnologies.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cibotechnologies.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cibotechnologies.com/resources/tag/news
- group: other
  title: ''
  type: Leadership
  url: https://www.cibotechnologies.com/team
- group: auth
  href: https://artifacts.apis.io/cibotechnologies/security/cibotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cibotechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cibotechnologies.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cibotechnologies.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.cibotechnologies.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cibotechnologies.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/cibotechnologies/terms/cibotechnologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cibotechnologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cibotechnologies/privacy/cibotechnologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cibotechnologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cibotechnologies/eligibility/cibotechnologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cibotechnologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cibotechnologies/ai-preferences/cibotechnologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cibotechnologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cibotechnologies/data-license/cibotechnologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cibotechnologies-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: Documentation page https://www.cibotechnologies.com/resources returns HTML with no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.cibotechnologies.com/resources
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Cibotechnologies provides a comprehensive platform for agricultural sustainability programs, offering data, modeling, reporting, and API integration to help agribusinesses, biofuel producers, governments, and nonprofits manage and scale their environmental initiatives. Their solutions include program management, impact modeling, data APIs, trusted advisor networks, and incentive stacking, enabling real‑time visibility and compliance across millions of acres.
image: https://50326165.fs1.hubspotusercontent-na1.net/hubfs/50326165/Imported_Blog_Media/CIBO-Crop-ID-300x170.png
layout: provider
modified: '2026-10-08'
name: Cibotechnologies
nav: Providers
network: true
overview: 'Cibotechnologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Sustainability, and Data.


  Cibotechnologies'' developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.56
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cibotechnologies/cibotechnologies-2026-11-03T124143.png
security:
- kind: domain-security
  name: Cibotechnologies Domain Security
  slug: cibotechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cibotechnologies
tags:
- Company
- Agriculture
- Sustainability
- Data
website: https://www.cibotechnologies.com
---
