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
  url: https://www.leona.health/en
- group: start
  title: ''
  type: SignUp
  url: https://web.leona.health/#/start
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.leona.health/en/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.leona.health/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Leona-Health
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leona.health/en/tyc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leona.health/en/privacidad
- group: agent
  href: https://artifacts.apis.io/leona/llms/leona-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leona-llms.txt
- group: auth
  href: https://artifacts.apis.io/leona/security/leona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leona-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/leona/terms/leona-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leona-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leona/privacy/leona-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leona-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leona/eligibility/leona-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leona-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leona/ai-preferences/leona-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leona-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leona/data-license/leona-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leona-data-license.yml
created: '2026-07-17'
description: Leona is a healthcare communication company building an AI co-pilot for doctors and medical teams who run their practices over WhatsApp. Patients keep messaging WhatsApp as they always have, while the clinician side moves into Leona, where work conversations are separated from personal ones, categorized and prioritized, summarized for context, and voice notes are transcribed. Teams delegate chats by role, keep internal notes on a patient that the patient never sees, and reuse templates for repeated answers. Founded by Caroline Merin (CEO, formerly COO at Rappi), Tom Chokel (CTO, formerly CTO at Modern Fertility) and Arela Solis (Head of Operations), Leona launched publicly in December 2025 and serves physicians across Latin America. It ships as iOS, Android and web clients and publishes no public developer API, SDKs or developer portal.
image: https://cdn.prod.website-files.com/67bf6d7eb42daf9be001e7e4/67c603fa1571094a4e0c25e3_OpenGraph2.avif
layout: provider
modified: '2026-07-19'
name: Leona
nav: Providers
network: true
overview: 'Leona is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Messaging, and WhatsApp.


  Leona''s developer surface includes signup flow, engineering blog, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.3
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
screenshot: https://apis.io/screenshots/leona/leona-2026-07-25T224921.png
security:
- kind: domain-security
  name: Leona Domain Security
  slug: leona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leona
tags:
- Company
- Health
- Healthcare
- Messaging
- WhatsApp
- Artificial Intelligence
- Patient Communication
- Latin America
- Mobile
website: https://www.leona.health/en
---
