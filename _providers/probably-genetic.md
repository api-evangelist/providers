---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.probablygenetic.com/blog
- group: auth
  href: https://artifacts.apis.io/probably-genetic/security/probably-genetic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probably-genetic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.probablygenetic.com/
- group: operate
  title: ''
  type: Support
  url: https://www.probablygenetic.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.probablygenetic.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.probablygenetic.com/legal/website-privacy-policy
- group: commercial
  href: https://artifacts.apis.io/probably-genetic/terms/probably-genetic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/probably-genetic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/probably-genetic/privacy/probably-genetic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/probably-genetic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/probably-genetic/eligibility/probably-genetic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/probably-genetic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/probably-genetic/ai-preferences/probably-genetic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/probably-genetic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/probably-genetic/data-license/probably-genetic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/probably-genetic-data-license.yml
created: '2026-07-17'
description: Probably Genetic is a healthcare company focused on rare disease diagnosis through genetic testing. It offers free targeted genetic testing programs for specific rare conditions (including alpha-mannosidosis, cerebrotendinous xanthomatosis, GRN-FTD, and SYNGAP1-related disorder), insurance-billed testing paired with genetic counselors, at-home saliva/cheek-swab collection kits, and physician-ordered genetic counseling. The platform has served more than 200,000 patients and partners with 50+ patient advocacy groups to advance rare disease research. This is a consumer-facing healthcare provider with no public API or developer program surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/probably-genetic.png
layout: provider
modified: '2026-10-06'
name: Probably Genetic
nav: Providers
network: true
overview: 'Probably Genetic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Genetic Testing, Rare Disease, and Diagnostics.


  Probably Genetic''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/probably-genetic/probably-genetic-2026-09-02T152058.png
security:
- kind: domain-security
  name: Probably Genetic Domain Security
  slug: probably-genetic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: probably-genetic
tags:
- Company
- Healthcare
- Genetic Testing
- Rare Disease
- Diagnostics
- Genetic Counseling
- Biotechnology
website: https://www.probablygenetic.com/
---
