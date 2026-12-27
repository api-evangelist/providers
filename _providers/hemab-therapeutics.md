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
  href: https://artifacts.apis.io/hemab-therapeutics/security/hemab-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemab-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hemab-therapeutics/llms/hemab-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hemab-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.hemab.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hemab.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hemab.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.hemab.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.hemab.com/news-media-hub
- group: company
  title: ''
  type: About
  url: https://www.hemab.com/about-us
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.hemab.com
- group: company
  title: ''
  type: Careers
  url: https://career.hitalento.com/hemab/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hemabaps/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/hemab_tx
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/hemab-therapeutics_stock/
- group: commercial
  href: https://artifacts.apis.io/hemab-therapeutics/terms/hemab-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hemab-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hemab-therapeutics/privacy/hemab-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hemab-therapeutics-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/hemab-therapeutics/ai-preferences/hemab-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hemab-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hemab-therapeutics/data-license/hemab-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hemab-therapeutics-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Hemab Therapeutics is a clinical-stage antibody biopharma whose only web properties are a Webflow marketing site and a third-party investor-relations host; www.hemab.com returns 404 for every OpenAPI, GraphQL and /.well-known/ path probed, and api./developer./docs.hemab.com do not resolve in DNS, so there is no API surface to profile.
  evidence:
  - status: 404
    url: https://www.hemab.com/openapi.json
  - status: 404
    url: https://www.hemab.com/.well-known/api-catalog
  - status: 404
    url: https://www.hemab.com/.well-known/agent-card.json
  - status: 404
    url: https://www.hemab.com/llms.txt
  - status: 200
    url: https://www.hemab.com/
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'Hemab Therapeutics is a clinical-stage biopharmaceutical company headquartered in Copenhagen, Denmark with a US presence in Cambridge, Massachusetts, developing prophylactic antibody-based therapeutics for serious, underserved bleeding and thrombotic disorders. Its modality-agnostic approach uses monoclonal and bispecific antibodies to stabilize coagulation proteins, prevent their premature breakdown, and direct them to sites of injury. The clinical pipeline targets Glanzmann Thrombasthenia (sutacimig, HMB-001), von Willebrand Disease (HMB-002), Factor VII deficiency and heavy menstrual bleeding. Hemab publishes a corporate marketing site, an investor relations site, and audience-specific sections for patients, caregivers and healthcare providers. It operates no public developer program: there is no developer portal, API reference, machine-readable specification, SDK, or webhook surface on any host it controls.'
image: https://cdn.prod.website-files.com/683e244b9c2c9828c10be2ed/68505c0989a11b7e82490360_Webclip.png
layout: provider
modified: '2026-08-22'
name: Hemab Therapeutics
nav: Providers
network: true
overview: 'Hemab Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Clinical Trials.


  Hemab Therapeutics'' developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 11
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
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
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
screenshot: https://apis.io/screenshots/hemab-therapeutics/hemab-therapeutics-2026-09-02T145721.png
security:
- kind: domain-security
  name: Hemab Therapeutics Domain Security
  slug: hemab-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hemab-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Clinical Trials
- Healthcare
- Rare Disease
- Hematology
- Denmark
website: https://www.hemab.com/
---
