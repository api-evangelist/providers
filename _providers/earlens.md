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
  href: https://artifacts.apis.io/earlens/security/earlens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earlens-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/earlens/llms/earlens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earlens-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.earlens.com/
- group: company
  title: ''
  type: About
  url: https://www.earlens.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.earlens.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.earlens.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/earlens
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.earlens.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.earlens.com/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://www.earlens.com/patient-faq
- group: operate
  title: ''
  type: ContactUs
  url: https://www.earlens.com/contact-us
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/earlens_stock/
- group: commercial
  href: https://artifacts.apis.io/earlens/terms/earlens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/earlens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/earlens/privacy/earlens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/earlens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/earlens/eligibility/earlens-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/earlens-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/earlens/ai-preferences/earlens-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/earlens-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/earlens/data-license/earlens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/earlens-data-license.yml
created: '2026-08-04'
description: Earlens Corporation is a privately held medical technology company in Menlo Park, California that makes the Earlens Contact Hearing Solution, a non-surgical, custom-fit direct-drive hearing device. Instead of amplifying sound through a speaker, a custom lens rests on the eardrum and is driven by light from an ear-tip, vibrating the eardrum directly to reproduce a broader frequency range than conventional hearing aids. Founded by Dr. Rodney Perkins, the company holds more than 180 patents, received FDA clearance for its second-generation system in 2019, and was named to TIME's Best Inventions of 2020. Earlens is sold through audiology and ENT providers and publishes a consumer and provider marketing site, patient support documents, and a news section. As of this profiling pass it publishes no public developer portal, API documentation, SDK, or machine-readable API contract.
image: https://www.earlens.com/images/Logo-Earlens-r-Mar19_cmyk_cmyk.jpg
layout: provider
modified: '2026-08-04'
name: EarLens
nav: Providers
network: true
overview: 'EarLens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hearing, Hearing Aids, Audiology, and Medical Devices.


  EarLens'' developer surface includes support, engineering blog, FAQ, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 13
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
    operational_transparency: 4.8
  previous_composite: 12.7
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
screenshot: https://apis.io/screenshots/earlens/earlens-2026-08-07T164624.png
security:
- kind: domain-security
  name: EarLens Domain Security
  slug: earlens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: earlens
tags:
- Company
- Hearing
- Hearing Aids
- Audiology
- Medical Devices
- Medical Technology
- Health
- Consumer Health
website: https://www.earlens.com/
---
