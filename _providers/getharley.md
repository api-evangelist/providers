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
  url: http://www.getharley.com
- group: company
  title: ''
  type: Blog
  url: https://www.getharley.com/knowledge
- group: operate
  title: ''
  type: Support
  url: mailto:hello@getharley.com
- group: start
  title: ''
  type: SignUp
  url: https://www.getharley.com/book-a-consultation
- group: start
  title: ''
  type: Login
  url: https://www.getharley.com/patients/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getharley.com/legal/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getharley.com/legal/website-terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/getharley/security/getharley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getharley-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/getharley/llms/getharley-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getharley-llms.txt
- group: commercial
  href: https://artifacts.apis.io/getharley/terms/getharley-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getharley-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getharley/privacy/getharley-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getharley-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getharley/eligibility/getharley-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getharley-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/getharley/data-license/getharley-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getharley-data-license.yml
created: '2026-07-17'
description: GetHarley is a UK-based telehealth and skincare platform delivering personalised, medical-grade skincare through online consultations. Patients answer questions about their skin concerns, book a video consultation, and are matched with one of a network of over 1,000 licensed dermatologists, aesthetic doctors, and plastic surgeons, who recommend a tailored regimen of medical-grade products delivered to the patient. GetHarley operates both a patient-facing storefront and a practitioner platform used by clinicians to manage recommendations, orders, and client relationships. Backed by Index Ventures, the company addresses concerns such as acne, fine lines, pigmentation, and ageing. As of this profile, GetHarley does not publish a public developer API, SDKs, or an MCP server; this record captures its identity, web properties, and probed domain-security posture for the API Evangelist network.
image: https://www.getharley.com/_next/static/media/getharley-cover.3sz1ufmqyim5m.jpg
layout: provider
modified: '2026-07-19'
name: GetHarley
nav: Providers
network: true
overview: 'GetHarley is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Telehealth, Healthcare, and Skincare.


  GetHarley''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.4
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
screenshot: https://apis.io/screenshots/getharley/getharley-2026-07-25T215733.png
security:
- kind: domain-security
  name: GetHarley Domain Security
  slug: getharley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getharley
tags:
- Company
- Business Applications
- Telehealth
- Healthcare
- Skincare
- Dermatology
- E-Commerce
- Consumer
website: http://www.getharley.com
---
