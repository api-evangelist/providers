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
  url: https://www.waymarkcare.com
- group: company
  title: ''
  type: Blog
  url: https://www.waymarkcare.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/waymark-care
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waymarkcare.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waymarkcare.com/terms
- group: operate
  title: ''
  type: Support
  url: mailto:questions@waymarkcare.com
- group: auth
  href: https://artifacts.apis.io/waymark/security/waymark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waymark-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/waymark/terms/waymark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/waymark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/waymark/privacy/waymark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/waymark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/waymark/eligibility/waymark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/waymark-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/waymark/data-license/waymark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/waymark-data-license.yml
created: '2026-07-17'
description: Waymark is a healthcare technology and services company that scales value-based, community-based care for people enrolled in Medicaid. In partnership with health plans and primary care providers, Waymark trains and employs local care teams — community health workers, care coordinators, licensed therapists, and pharmacists — and equips them with predictive technology that identifies high-risk patients and coordinates interventions addressing the social determinants of health such as housing, food security, transportation, medication management, and behavioral health. The model is designed to reduce avoidable hospitalizations and emergency room visits, and Waymark operates community-based care across Ohio, Virginia, and Washington. The company is backed by Andreessen Horowitz (a16z), NEA, Lux Capital, and CVS Health Ventures. Waymark publishes no public developer API or documentation surface; this profile captures the company identity and its public web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/waymark.png
layout: provider
modified: '2026-07-21'
name: Waymark
nav: Providers
network: true
overview: 'Waymark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medicaid, Community Health, and Value-Based Care.


  Waymark''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.43
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/waymark/waymark-2026-09-02T170507.png
security:
- kind: domain-security
  name: Waymark Domain Security
  slug: waymark-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: waymark
tags:
- Company
- Healthcare
- Medicaid
- Community Health
- Value-Based Care
- Care Coordination
- Population Health
website: https://www.waymarkcare.com
---
