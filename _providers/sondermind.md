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
  href: https://artifacts.apis.io/sondermind/security/sondermind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sondermind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sondermind.com/
- group: start
  title: ''
  type: Login
  url: https://api.sondermind.com
- group: operate
  title: ''
  type: Support
  url: https://www.sondermind.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.sondermind.com/resources/articles-and-content/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sondermind.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sondermind.com/terms-of-service/
- group: agent
  href: https://artifacts.apis.io/sondermind/llms/sondermind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sondermind-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sondermind/terms/sondermind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sondermind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sondermind/privacy/sondermind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sondermind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sondermind/eligibility/sondermind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sondermind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sondermind/ai-preferences/sondermind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sondermind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sondermind/data-license/sondermind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sondermind-data-license.yml
created: '2026-07-17'
description: SonderMind is a Denver-based mental health company operating a measurement-based behavioral healthcare platform that connects people to licensed therapists and psychiatrists who have availability, accept insurance, and specialize in their needs. It offers virtual and in-person therapy and psychiatry across all 50 U.S. states, along with enterprise offerings for health systems, physician practices, payers, and Veterans. SonderMind is a General Catalyst portfolio company. As of this profile it publishes a consumer and clinician web platform (with a member/provider sign-in at api.sondermind.com) but no public developer API, developer portal, SDKs, or API documentation; this repository tracks SonderMind's public web, content, and identity surface for the API Evangelist network.
image: https://sm-cms-artifacts-prod.s3.amazonaws.com/SM_Open_Graph_0690ed4efa.png
layout: provider
modified: '2026-07-21'
name: Sondermind
nav: Providers
network: true
overview: 'Sondermind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Healthcare, Telehealth, and Therapy.


  Sondermind''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.0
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
screenshot: https://apis.io/screenshots/sondermind/sondermind-2026-09-02T160211.png
security:
- kind: domain-security
  name: Sondermind Domain Security
  slug: sondermind-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sondermind
tags:
- Company
- Mental Health
- Healthcare
- Telehealth
- Therapy
- Psychiatry
- Behavioral Health
- Digital Health
- HIPAA
website: https://www.sondermind.com/
---
