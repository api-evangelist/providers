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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.angitiabio.com/
- group: company
  title: ''
  type: About
  url: https://www.angitiabio.com/aboutus
- group: company
  title: ''
  type: News
  url: https://www.angitiabio.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.angitiabio.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.angitiabio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.angitiabio.com/privacypolicy
- group: other
  href: https://artifacts.apis.io/angitia-biopharmaceuticals/well-known/angitia-biopharmaceuticals-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/angitia-biopharmaceuticals-robots.txt
- group: auth
  href: https://artifacts.apis.io/angitia-biopharmaceuticals/security/angitia-biopharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angitia-biopharmaceuticals-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/angitia-biopharmaceuticals/terms/angitia-biopharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/angitia-biopharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/angitia-biopharmaceuticals/privacy/angitia-biopharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/angitia-biopharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/angitia-biopharmaceuticals/eligibility/angitia-biopharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/angitia-biopharmaceuticals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/angitia-biopharmaceuticals/ai-preferences/angitia-biopharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/angitia-biopharmaceuticals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/angitia-biopharmaceuticals/data-license/angitia-biopharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/angitia-biopharmaceuticals-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Angitia is a clinical-stage drug developer whose product is a bispecific antibody, not software; angitiabio.com is a seven-page corporate brochure site and every API discovery path on it returns 404, with api., developer., docs. and portal.angitiabio.com all NXDOMAIN.
  evidence:
  - status: 404
    url: https://www.angitiabio.com/openapi.json
  - status: 404
    url: https://www.angitiabio.com/.well-known/agent-card.json
  - status: 404
    url: https://www.angitiabio.com/developers
  - status: 200
    url: https://www.angitiabio.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Angitia Biopharmaceuticals is a clinical-stage biopharmaceutical company founded in 2018, headquartered at 3027 Townsgate Road, Westlake Village, California, with research and development operations in Guangzhou, China. It discovers and develops biologic therapeutics for serious musculoskeletal diseases, including osteoporosis, osteogenesis imperfecta, bone metastasis, osteoarthritis and muscle disorders. Its clinical pipeline is led by AGA2118 and AGA2115, bispecific antibodies targeting sclerostin and DKK1, alongside AGA111 in lumbar interbody fusion. The company closed a $120 million Series C financing in December 2024 led by Bain Capital Life Sciences. Angitia is a drug developer, not a software vendor: it publishes no API, developer portal, SDK, machine-readable specification, or technology platform of any kind. Its only machine-readable public surface is an XML sitemap and a robots.txt carrying Cloudflare-managed Content-Signal directives that reserve AI training rights.'
image: https://www.angitiabio.com/home/img/logo.png
layout: provider
modified: '2026-08-06'
name: Angitia Biopharmaceuticals
nav: Providers
network: true
overview: 'Angitia Biopharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biopharmaceutical, Pharmaceuticals, and Life Sciences.


  Angitia Biopharmaceuticals'' developer surface includes product news, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 11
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
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/angitia-biopharmaceuticals/angitia-biopharmaceuticals-2026-08-07T161410.png
security:
- kind: domain-security
  name: Angitia Biopharmaceuticals Domain Security
  slug: angitia-biopharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: angitia-biopharmaceuticals
tags:
- Company
- Biotechnology
- Biopharmaceutical
- Pharmaceuticals
- Life Sciences
- Drug Development
- Clinical Trials
- Healthcare
- Musculoskeletal
- Therapeutics
website: https://www.angitiabio.com/
---
