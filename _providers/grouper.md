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
  href: https://artifacts.apis.io/grouper/security/grouper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grouper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellogrouper.com
- group: operate
  title: ''
  type: Support
  url: https://hellogrouper.com/get-help/
- group: start
  title: ''
  type: SignUp
  url: https://hello.hellogrouper.com/enroll
- group: start
  title: ''
  type: Login
  url: https://grouper.hellogrouper.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellogrouper.com/app-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellogrouper.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/grouper/terms/grouper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grouper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grouper/privacy/grouper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grouper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grouper/eligibility/grouper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grouper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grouper/ai-preferences/grouper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grouper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grouper/data-license/grouper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grouper-data-license.yml
created: '2026-07-17'
description: Grouper, operated by Element3 Health, Inc. (d/b/a Grouper) and headquartered in Boston, Massachusetts, is a healthy-aging benefit company that connects older adults to social clubs, group activities, and virtual community programming through health plans. Its consumer product, "Hello by Grouper," is a membership platform offering live and on-demand instructor-led virtual classes, research-based monthly brain-health challenges, and members-only online events, with the goal of keeping members active, socially connected, and healthier as they age. Grouper distributes primarily through Medicare Advantage and other health-plan partners rather than a direct developer channel; it publishes no public developer portal, API, or SDK surface as of this profile, which was added to the API Evangelist network as a venture (a16z-associated) portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grouper.png
layout: provider
modified: '2026-07-19'
name: Grouper
nav: Providers
network: true
overview: 'Grouper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthy Aging, Health and Wellness, Older Adults, and Medicare Advantage.


  Grouper''s developer surface includes support, signup flow, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grouper/grouper-2026-07-25T220347.png
security:
- kind: domain-security
  name: Grouper Domain Security
  slug: grouper-domain-security
  summary_line: TLSv1.3 · DMARC
slug: grouper
tags:
- Company
- Healthy Aging
- Health and Wellness
- Older Adults
- Medicare Advantage
- Social Connection
- Membership
- Consumer Health
website: https://hellogrouper.com
---
