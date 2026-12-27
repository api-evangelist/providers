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
  href: https://artifacts.apis.io/atticus/security/atticus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atticus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atticus.com
- group: operate
  title: ''
  type: Support
  url: https://help.atticus.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.atticus.com/advice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atticus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atticus.com/privacy
- group: commercial
  href: https://artifacts.apis.io/atticus/terms/atticus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atticus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atticus/privacy/atticus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atticus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atticus/eligibility/atticus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atticus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atticus/ai-preferences/atticus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atticus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atticus/data-license/atticus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atticus-data-license.yml
created: '2026-07-17'
description: Atticus is a consumer legal-technology law firm, launched in 2019 and backed by Forerunner Ventures, True Ventures, and GV, that helps Americans in crisis get the benefits and aid they deserve. It began with Social Security Disability and has expanded to workers' compensation, VA benefits, and other government-aid programs. Atticus combines a free online qualification quiz, on-staff lawyers and client advocates reachable by phone, text, or chat, and a matching engine that connects each client with vetted attorneys from a network of 100+ top firms who work on contingency. It has helped tens of thousands of people access billions of dollars in life-changing aid. Atticus is a consumer-facing service company and does not publish a public developer API, SDKs, or developer portal.
image: https://images.atticus.com/logos/og_logo.png
layout: provider
modified: '2026-07-18'
name: Atticus
nav: Providers
network: true
overview: 'Atticus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Legal, Legal Tech, and Disability Benefits.


  Atticus'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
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
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atticus/atticus-2026-07-25T201632.png
security:
- kind: domain-security
  name: Atticus Domain Security
  slug: atticus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atticus
tags:
- Company
- Consumer
- Legal
- Legal Tech
- Disability Benefits
- Workers Compensation
- Government Benefits
- Access to Justice
website: https://www.atticus.com
---
