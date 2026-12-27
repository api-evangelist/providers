---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/transfr/security/transfr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transfr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transfrinc.com/
- group: company
  title: ''
  type: Blog
  url: https://transfrinc.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://transfrinc.com/pricing
- group: commercial
  href: https://artifacts.apis.io/transfr/plans/transfr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transfr-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transfrinc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transfrinc.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.transfrinc.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.transfrinc.com/login
- group: agent
  href: https://artifacts.apis.io/transfr/llms/transfr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transfr-llms.txt
- group: commercial
  href: https://artifacts.apis.io/transfr/terms/transfr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transfr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transfr/privacy/transfr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transfr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transfr/eligibility/transfr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transfr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/transfr/data-license/transfr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transfr-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Transfr ships VR training only as an end-user product — its full sitemap contains no developer, API or integration page, its dashboard SPA bundle references no API host, and rostering/SSO is delegated to Clever, ClassLink and Canvas rather than to a Transfr API.
  evidence:
  - status: 200
    url: https://transfrinc.com/sitemap.xml
  - status: 404
    url: https://transfrinc.com/openapi.json
  - status: 404
    url: https://transfrinc.com/llms.txt
  - status: 404
    url: https://transfrinc.com/.well-known/api-catalog
  - status: 0
    url: https://api.transfrinc.com/
  reason: no-developer-program
  state: none
created: '2026-08-30'
description: Transfr Inc. is a New York City based workforce-education company that builds immersive virtual-reality job-training simulations for schools, colleges, workforce development boards, non-profits and justice-impacted programs. Its two products are Transfr Trek, a career-exploration program covering more than 150 occupations, and Transfr Train, hands-on VR skills training across sectors including manufacturing, healthcare, construction, automotive, aviation, diesel technology, electrical construction and hospitality. Learner and classroom data is administered through the Transfr dashboard, with rostering and single sign-on delivered through third-party education platforms (Clever, ClassLink, Canvas) rather than through a Transfr-published API. As of this profiling pass Transfr publishes no public developer program, API reference or machine-readable contract.
image: https://cdn.prod.website-files.com/695eb16b152dcf308e340d64/6983d1ad02da087c55e14cda_Favicon.svg
layout: provider
modified: '2026-08-30'
name: Transfr
nav: Providers
network: true
overview: 'Transfr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Workforce Development, Virtual Reality, and Training.


  Transfr''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: Transfr Plans Pricing
  plan_count: 3
  slug: transfr-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 21.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance: null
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
screenshot: https://apis.io/screenshots/transfr/transfr-2026-09-02T164124.png
security:
- kind: domain-security
  name: Transfr Domain Security
  slug: transfr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transfr
tags:
- Company
- Education
- Workforce Development
- Virtual Reality
- Training
- Career Exploration
- EdTech
- Simulation
website: https://transfrinc.com/
---
