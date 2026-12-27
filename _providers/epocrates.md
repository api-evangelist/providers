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
  url: http://www.epocrates.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epocrates.com/discover/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epocrates.com/discover/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.epocrates.com/online/feedback
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.epocrates.com/discover/faq
- group: auth
  href: https://artifacts.apis.io/epocrates/security/epocrates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epocrates-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/epocrates/terms/epocrates-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epocrates-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epocrates/privacy/epocrates-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epocrates-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/epocrates/eligibility/epocrates-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epocrates-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/epocrates/ai-preferences/epocrates-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/epocrates-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/epocrates/data-license/epocrates-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epocrates-data-license.yml
created: '2026-07-17'
description: 'Epocrates is a mobile clinical reference application, part of athenahealth, relied on by healthcare professionals for more than 25 years to support point-of-care decisions. It provides a drug reference database, a drug-drug interaction checker, a pill identifier, clinical practice guidelines, medical calculators, and a herbs and supplements reference, with the premium epocrates+ subscription adding expanded content. Epocrates does not publish a public developer API or SDK; this profile captures the company''s public web identity and domain-security posture for the API Evangelist network. Sector: healthcare.'
image: https://cdn.prod.website-files.com/677fcc59828e8254194b675f/68514dba3d8045d448f62ced_icon.png
layout: provider
modified: '2026-07-19'
name: Epocrates
nav: Providers
network: true
overview: 'Epocrates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Reference, Drug Database, and Clinical Decision Support.


  Epocrates'' developer surface includes support and 10 more developer resources.'
random_paper: 6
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
    artifact_dirs: 8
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
screenshot: https://apis.io/screenshots/epocrates/epocrates-2026-07-25T213528.png
security:
- kind: domain-security
  name: Epocrates Domain Security
  slug: epocrates-domain-security
  summary_line: TLSv1.3 · DMARC
slug: epocrates
tags:
- Company
- Healthcare
- Medical Reference
- Drug Database
- Clinical Decision Support
- Drug Interactions
- Mobile App
- Athenahealth
website: http://www.epocrates.com/
---
