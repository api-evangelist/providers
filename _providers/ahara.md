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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ahara/security/ahara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ahara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foodhealthcollective.org/
- group: operate
  title: ''
  type: Support
  url: https://foodhealthcollective.org/partner
- group: company
  title: ''
  type: Blog
  url: https://foodhealthcollective.org/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foodhealthcollective.org/privacy
- group: commercial
  href: https://artifacts.apis.io/ahara/plans/ahara-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ahara-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ahara/privacy/ahara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ahara-privacy-policy.yml
coverage:
  checked: '2026-09-13'
  detail: AHARA rebranded to Food Health Collective in late 2024 and sells a dietitian-led personalized-nutrition program and a consumer iOS app (Food Health Rx) to employers, health plans and providers — its live Webflow site at foodhealthcollective.org has no developer, docs, API or integration section anywhere in its 15-URL sitemap, the legacy ahara.com domain is registrar-suspended (clientHold, NXDOMAIN on every label including the app/auth subdomains certificate transparency shows once existed), eatahara.com fails the TLS handshake, and there is no GitHub organization or first-party package on npm or PyPI.
  evidence:
  - status: 404
    url: https://foodhealthcollective.org/openapi.json
  - status: 404
    url: https://foodhealthcollective.org/.well-known/api-catalog
  - status: 404
    url: https://foodhealthcollective.org/llms.txt
  - status: 200
    url: https://foodhealthcollective.org/sitemap.xml
  - status: 404
    url: https://ahara.health/
  - status: 0
    url: https://www.ahara.com/
  - status: 0
    url: https://eatahara.com/
  reason: no-developer-program
  state: none
created: '2026-09-13'
description: 'AHARA is a Los Angeles personalized-nutrition company founded in 2022 by physician nutritionist Dr. Melina Jampolis and The RealReal founder Julie Wainwright, funded with a $10.25M seed round led by Greycroft. It pairs a health questionnaire and at-home genetic, epigenetic and blood-biomarker testing with registered-dietitian guidance and a consumer app (Food Health Rx) that turns the results into a personalized food-as-medicine plan, sold direct to consumers and through employers, health plans and providers. In late 2024 the company rebranded as Food Health Collective and moved its web presence to foodhealthcollective.org; the original ahara.com domain is now registrar-suspended (clientHold, NXDOMAIN) and the ahara.health Squarespace site has expired. AHARA operates no developer program: there is no portal, no documentation, no API reference, no public package, no GitHub organization and no machine-readable contract on any host it controls.'
image: https://cdn.prod.website-files.com/653ab111bff5168524434e6f/674ce9a6714fc3b7bc89e07f_1.png
layout: provider
modified: '2026-09-13'
name: AHARA
nav: Providers
network: true
overview: 'AHARA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Nutrition, Personalized Nutrition, and Digital Health.


  AHARA''s developer surface includes support, engineering blog, and 5 more developer resources.'
plans:
- name: AHARA Plans Pricing
  plan_count: 0
  slug: ahara-plans-pricing
random_paper: 29
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ahara/ahara-2026-10-11T093212.png
security:
- kind: domain-security
  name: AHARA Domain Security
  slug: ahara-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ahara
tags:
- Company
- Health
- Nutrition
- Personalized Nutrition
- Digital Health
- Food as Medicine
- Preventive Health
- Consumer Health
- Employer Benefits
- Health Plans
- Mobile App
- Wellness
website: https://foodhealthcollective.org/
---
