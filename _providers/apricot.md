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
  url: https://www.apricothealth.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.apricothealth.ai/articles
- group: start
  title: ''
  type: Login
  url: https://app.apricothealth.ai/auth/signin
- group: operate
  title: ''
  type: Support
  url: https://www.apricothealth.ai/contact
- group: auth
  title: ''
  type: Compliance
  url: https://www.apricothealth.ai/articles/soc2
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apricothealth.ai/disclosures/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apricothealth.ai/disclosures/privacy-policy
- group: auth
  href: https://artifacts.apis.io/apricot/security/apricot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apricot-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/apricot/terms/apricot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apricot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apricot/privacy/apricot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apricot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apricot/eligibility/apricot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apricot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apricot/ai-preferences/apricot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apricot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apricot/data-license/apricot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apricot-data-license.yml
created: '2026-07-17'
description: Apricot is an AI-native clinical documentation platform for home health and post-acute care agencies, founded by home-health operator Trent Smith and headquartered in Oklahoma. Its software cuts start-of-care (SOC) and OASIS documentation time by up to 85% and QA time by up to 40%, automating medication reconciliation, wound documentation, ICD coding recommendations, and narrative generation while capturing vitals, photos, signatures, and voice notes in the home and syncing to each agency's EMR configuration. Apricot is HIPAA and SOC 2 compliant and raised a Series A led by Insight Partners in 2025. This API Evangelist profile tracks the company's public web presence; Apricot currently publishes no public API, developer portal, or SDKs.
image: https://cdn.prod.website-files.com/66bb9ace1660b172e0cc3580/685c3ca0c47839850c82b54a_fav256.png
layout: provider
modified: '2026-07-18'
name: Apricot
nav: Providers
network: true
overview: 'Apricot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Post-Acute Care, and Clinical Documentation.


  Apricot''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apricot/apricot-2026-07-25T200904.png
security:
- kind: domain-security
  name: Apricot Domain Security
  slug: apricot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apricot
tags:
- Company
- Healthcare
- Home Care
- Post-Acute Care
- Clinical Documentation
- Artificial Intelligence
- HIPAA
- OASIS
website: https://www.apricothealth.ai/
---
