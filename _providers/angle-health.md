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
- group: auth
  href: https://artifacts.apis.io/angle-health/security/angle-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angle-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anglehealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform-partners.anglehealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anglehealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.anglehealth.com/api-platform-quoting
- group: company
  title: ''
  type: Blog
  url: https://www.anglehealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.anglehealth.com/faqs
- group: start
  title: ''
  type: Login
  url: https://broker.anglehealth.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anglehealth.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anglehealth.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://broker-status.anglehealth.com/
- group: agent
  href: https://artifacts.apis.io/angle-health/llms/angle-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angle-health-llms.txt
- group: design
  href: https://artifacts.apis.io/angle-health/lifecycle/angle-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/angle-health-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/angle-health/terms/angle-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/angle-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/angle-health/privacy/angle-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/angle-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/angle-health/eligibility/angle-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/angle-health-eligibility.yml
created: '2026-07-17'
description: Angle Health is a San Francisco-based, AI-native health insurance company offering full-stack, level-funded group health plans for small and mid-sized employers. Its platform pairs rapid, firm, bindable quoting with a modern benefits-administration experience that integrates with 100+ payroll and HRIS systems, a member care team, iOS/Android mobile apps, and pharmacy benefits (AngleRx). Angle also runs a partner API platform that lets quoting platforms, broker technology providers, and MGAs generate fully underwritten, firm, bindable level-funded quotes in minutes, along with automated proposal generation and member health scorecards with risk and cost-driver analysis. Developer documentation lives in an access-on-request partner portal.
image: https://cdn.prod.website-files.com/659d6c01f923fc3fc56e1a2e/6617dd981ac016fbdea65dc0_webclip.png
layout: provider
modified: '2026-07-17'
name: Angle Health
nav: Providers
network: true
overview: 'Angle Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Insurance, Insurtech, and Employee Benefits.


  Angle Health''s developer surface includes documentation, API reference, engineering blog, support, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/angle-health/angle-health-2026-07-25T200246.png
security:
- kind: domain-security
  name: Angle Health Domain Security
  slug: angle-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: angle-health
tags:
- Company
- Health Insurance
- Insurance
- Insurtech
- Employee Benefits
- Healthcare
- Quoting
- Health
- API Platform
website: https://www.anglehealth.com/
---
