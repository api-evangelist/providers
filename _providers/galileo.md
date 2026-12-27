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
  url: https://galileo.io/resources/blog
- group: company
  title: ''
  type: Website
  url: https://galileo.io/
- group: company
  title: ''
  type: About
  url: https://galileo.io/about
- group: company
  title: ''
  type: Careers
  url: https://galileo.io/careers
- group: start
  title: ''
  type: Signup
  url: https://galileo.io/individuals
- group: commercial
  title: ''
  type: TermsOfService
  url: https://galileo.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galileo.io/legal/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://galileo.io/resources/press
- group: agent
  href: https://artifacts.apis.io/galileo/llms/galileo-llms.txt
  title: galileo.io llms.txt (provider-published)
  type: LlmsTxt
  url: llms/galileo-llms.txt
- group: auth
  href: https://artifacts.apis.io/galileo/security/galileo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galileo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/galileo/well-known/galileo-well-known.yml
  title: well-known probe index (no documents published)
  type: WellKnown
  url: well-known/galileo-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/galileo/terms/galileo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/galileo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/galileo/privacy/galileo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/galileo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/galileo/eligibility/galileo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/galileo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/galileo/ai-preferences/galileo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/galileo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/galileo/data-license/galileo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/galileo-data-license.yml
created: '2026-07-17'
description: 'Galileo (galileo.io, formerly reached at galileohealth.com) is a value-based, digitally enabled healthcare delivery company founded by Tom X. Lee (previously Epocrates and One Medical). It delivers 24/7 primary and multi-specialty care through a mobile app, in-home visits, mobile clinics, and virtual care, combining a proprietary clinical technology platform, a recruited network of primary-care and specialist clinicians, and hospitality-style member support. Galileo operates a fully bilingual (English/Spanish) platform and serves individuals and families, employers, small businesses, and health plans through membership and population- health partnerships. It is a care-delivery business, not an API platform: as of this profile Galileo publishes no public developer API, SDKs, or developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/galileo.png
layout: provider
modified: '2026-10-06'
name: Galileo
nav: Providers
network: true
overview: 'Galileo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Primary Care.


  Galileo''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.05
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.0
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
screenshot: https://apis.io/screenshots/galileo/galileo-2026-07-25T215357.png
security:
- kind: domain-security
  name: Galileo Domain Security
  slug: galileo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: galileo
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Primary Care
- Multi-Specialty Care
- Value-Based Care
- Virtual Care
- Health Plans
- Employer Health
- Platform
website: https://galileo.io/
---
