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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/voiio/security/voiio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voiio-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voiio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voiio
- group: company
  title: ''
  type: Website
  url: https://voiio.de/
- group: docs
  title: ''
  type: Documentation
  url: https://voiio.de/unsere-kernbereiche
- group: design
  href: https://artifacts.apis.io/voiio/json-ld/voiio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voiio-context.jsonld
- group: design
  href: https://artifacts.apis.io/voiio/vocabulary/voiio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voiio-vocabulary.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voiio.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voiio.app/en/privacy/policy/
- group: company
  title: ''
  type: Blog
  url: https://voiio.de/blog
- group: commercial
  href: https://artifacts.apis.io/voiio/terms/voiio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voiio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voiio/privacy/voiio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voiio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voiio/eligibility/voiio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voiio-eligibility.yml
created: '2025-01-20'
description: Voiio is a German employee assistance and work-life balance platform, positioning itself as "#1 in Work-Life-Balance" in the German market. The platform provides employee support across all life stages (family planning, childcare, eldercare, personal wellness, career support) through digital services, coaching, live lectures, expert referrals, and a 24/7 accessible portal. Integration with employer systems is available via Magic Links (authenticated deep-link URLs) and a white-label customization approach. No public REST API or developer portal has been identified; integrations are enterprise-contract based.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voiio.png
jsonld:
- class_count: 12
  name: Voiio Context
  property_count: 0
  slug: voiio-context
layout: provider
modified: '2026-05-03'
name: Voiio
nav: Providers
network: true
overview: 'Voiio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Assistance, Human Resources, Wellbeing, Work-Life Balance, and EAP.


  The Voiio catalog on APIs.io includes 1 JSON-LD context.


  Voiio''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.35
      facet: regulatory
      mean: 18.8
      score: 16.5
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voiio/voiio-2026-06-20T201130.png
security:
- kind: domain-security
  name: Voiio Domain Security
  slug: voiio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voiio
tags:
- Employee Assistance
- Human Resources
- Wellbeing
- Work-Life Balance
- EAP
- Germany
website: https://voiio.de/
---
