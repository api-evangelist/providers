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
  url: https://www.hubs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hubs.com/help-center/
- group: docs
  title: ''
  type: APIReference
  url: https://3dhubs.docs.apiary.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hubs.com/help-center/how-to-get-a-quote/
- group: operate
  title: ''
  type: Support
  url: https://www.hubs.com/help-center/
- group: company
  title: ''
  type: Blog
  url: https://www.hubs.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.hubs.com/manufacture/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.hubs.com/manufacture/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hubs.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hubs.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/hubs/security/hubs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hubs/terms/hubs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hubs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hubs/privacy/hubs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hubs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hubs/eligibility/hubs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hubs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hubs/ai-preferences/hubs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hubs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hubs/data-license/hubs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hubs-data-license.yml
created: '2026-07-17'
description: Hubs, now operating as Protolabs Network and formerly known as 3D Hubs, is an on-demand digital manufacturing platform founded in Amsterdam in 2013 and acquired by Protolabs in 2021. It gives engineers and product teams instant online quoting, automated design-for-manufacturing analysis, and access to a vetted global network of more than 250 manufacturing partners for CNC machining, 3D printing, sheet metal fabrication, and injection molding, from low-volume prototyping through production-scale runs. Hubs was backed by Balderton Capital prior to the Protolabs acquisition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hubs.png
layout: provider
modified: '2026-07-19'
name: hubs
nav: Providers
network: true
overview: 'hubs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, On-Demand Manufacturing, Digital Manufacturing, and 3D Printing.


  hubs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.4
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance: null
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
screenshot: https://apis.io/screenshots/hubs/hubs-2026-07-25T221619.png
security:
- kind: domain-security
  name: hubs Domain Security
  slug: hubs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hubs
tags:
- Company
- Manufacturing
- On-Demand Manufacturing
- Digital Manufacturing
- 3D Printing
- CNC Machining
- Injection Molding
- Sheet Metal Fabrication
- Hardware
website: https://www.hubs.com/
---
