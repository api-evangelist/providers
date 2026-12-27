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
  url: http://www.stanzaliving.com
- group: company
  title: ''
  type: Blog
  url: https://www.stanzaliving.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stanzaliving.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stanzaliving.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.stanzaliving.com/contact-us
- group: auth
  href: https://artifacts.apis.io/stanza-living/security/stanza-living-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stanza-living-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/stanza-living/llms/stanza-living-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stanza-living-llms.txt
- group: commercial
  href: https://artifacts.apis.io/stanza-living/terms/stanza-living-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stanza-living-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stanza-living/privacy/stanza-living-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stanza-living-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stanza-living/eligibility/stanza-living-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stanza-living-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stanza-living/ai-preferences/stanza-living-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stanza-living-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stanza-living/data-license/stanza-living-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stanza-living-data-license.yml
created: '2026-07-17'
description: Stanza Living is one of India's largest managed accommodation and co-living platforms, founded in 2017 by IIM-Ahmedabad alumni Anindya Dutta and Sandeep Dalmia and headquartered in Gurugram. It provides professionally managed, fully furnished, brokerage-free residences — student housing, co-living for working professionals, and managed apartments — across 24+ Indian cities, operating 450+ residences and more than 70,000 beds under the promise of "your second home in a new city." The company is backed by investors including Accel, Falcon Edge, Sequoia Capital and Matrix Partners. Stanza Living operates as a consumer web and mobile brand for discovering, booking and living in managed accommodation, and does not publish a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stanza-living.png
layout: provider
modified: '2026-07-21'
name: Stanza Living
nav: Providers
network: true
overview: 'Stanza Living is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Co-Living, Managed Accommodation, and Student Housing.


  Stanza Living''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stanza-living/stanza-living-2026-09-02T160757.png
security:
- kind: domain-security
  name: Stanza Living Domain Security
  slug: stanza-living-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stanza-living
tags:
- Company
- Consumer
- Co-Living
- Managed Accommodation
- Student Housing
- Real Estate
- PropTech
- Hospitality
- India
website: http://www.stanzaliving.com
---
