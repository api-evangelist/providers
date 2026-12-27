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
  type: Website
  url: https://www.gatherhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gatherhealth.com/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gatherhealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gatherhealth.com/terms-of-service
- group: auth
  href: https://artifacts.apis.io/gatherhealth/security/gatherhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatherhealth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gatherhealth/terms/gatherhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gatherhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gatherhealth/privacy/gatherhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gatherhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gatherhealth/eligibility/gatherhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gatherhealth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gatherhealth/data-license/gatherhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gatherhealth-data-license.yml
created: '2026-07-17'
description: Gather Health is a Boston-area primary care organization delivering team-based, community-centered medical care for seniors aged 65+ on Medicare. Operating neighborhood locations across Quincy, Lynn, Dorchester, and Brockton, each patient is supported by a care team of a primary care provider, a "Gather Guide," and a medical technician, with both in-office and home-based visits, care coordination with specialists and hospitals, and 24/7 urgent care support. Gather Health is a portfolio company of Khosla Ventures. As a care-delivery organization it does not publish a public developer API or developer portal; it uses athenahealth for its patient portal. This profile is maintained in the API Evangelist network as a company identity record.
image: https://cdn.prod.website-files.com/69a1b5252e73c35d22471dca/69b97938637a0ce38d3ce9ee_logo.svg
layout: provider
modified: '2026-07-19'
name: Gatherhealth
nav: Providers
network: true
overview: 'Gatherhealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, Senior Care, and Medicare.


  Gatherhealth''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gatherhealth/gatherhealth-2026-07-25T215501.png
security:
- kind: domain-security
  name: Gatherhealth Domain Security
  slug: gatherhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: gatherhealth
tags:
- Company
- Healthcare
- Primary Care
- Senior Care
- Medicare
- Value-Based Care
- Health Services
website: https://www.gatherhealth.com/
---
