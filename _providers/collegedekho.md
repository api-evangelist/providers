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
- group: other
  href: https://artifacts.apis.io/collegedekho/hosts/collegedekho-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collegedekho-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.collegedekho.com/terms-and-conditions-refund-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.collegedekho.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.collegedekho.com/te/news/
- group: auth
  href: https://artifacts.apis.io/collegedekho/security/collegedekho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collegedekho-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.collegedekho.com
- group: commercial
  href: https://artifacts.apis.io/collegedekho/terms/collegedekho-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collegedekho-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collegedekho/privacy/collegedekho-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collegedekho-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collegedekho/eligibility/collegedekho-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collegedekho-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collegedekho/ai-preferences/collegedekho-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collegedekho-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collegedekho/data-license/collegedekho-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collegedekho-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.collegedekho.com
  - status: 403
    url: https://equityzen.com/company/collegedekho
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: CollegeDekho is an Indian education technology platform that helps students discover, compare, and apply to colleges and universities across India. It offers tools for exam preparation, career guidance, and admission counseling, aggregating data on courses, fees, placements, and rankings to assist students and parents in making informed decisions about higher education.
image: https://static.collegedekho.com/static-v3/images/new_ui/common/logo.png
layout: provider
modified: '2026-10-09'
name: Collegedekho
nav: Providers
network: true
overview: Collegedekho is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Technology, India, and College Search.
random_paper: 14
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/collegedekho/collegedekho-2026-11-03T124858.png
security:
- kind: domain-security
  name: Collegedekho Domain Security
  slug: collegedekho-domain-security
  summary_line: TLSv1.3 · DMARC
slug: collegedekho
tags:
- Company
- Education
- Technology
- India
- College Search
website: https://www.collegedekho.com
---
