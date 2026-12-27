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
  type: Blog
  url: https://www.rightwayhealthcare.com/resources/blog
- group: company
  title: ''
  type: Website
  url: https://www.rightwayhealthcare.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightwayhealthcare.com/terms-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rightwayhealthcare.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rightwayhealthcare/security/rightwayhealthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightwayhealthcare-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rightwayhealthcare/terms/rightwayhealthcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rightwayhealthcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rightwayhealthcare/privacy/rightwayhealthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rightwayhealthcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rightwayhealthcare/eligibility/rightwayhealthcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rightwayhealthcare-eligibility.yml
created: '2026-07-17'
description: Rightway Healthcare is a healthcare navigation and pharmacy benefits management (PBM) company that pairs a transparent, 100% pass-through PBM built by pharmacists with clinical care navigation that helps members understand their benefits, resolve billing questions, and connect with the right care. Rightway serves employers and their members through web and mobile apps rather than a public developer program. This profile was surfaced as a portfolio company of khosla-ventures and added to the API Evangelist network; as of this enrichment pass Rightway publishes no public API, developer portal, or SDKs, so the captured artifacts are limited to a domain-security probe and verified public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rightwayhealthcare.png
layout: provider
modified: '2026-10-06'
name: Rightway Healthcare
nav: Providers
network: true
overview: 'Rightway Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy Benefits, PBM, and Care Navigation.


  Rightway Healthcare''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/rightwayhealthcare/rightwayhealthcare-2026-09-02T153820.png
security:
- kind: domain-security
  name: Rightway Healthcare Domain Security
  slug: rightwayhealthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rightwayhealthcare
tags:
- Company
- Healthcare
- Pharmacy Benefits
- PBM
- Care Navigation
- Health Benefits
- Employee Benefits
- Digital Health
website: https://www.rightwayhealthcare.com/
---
