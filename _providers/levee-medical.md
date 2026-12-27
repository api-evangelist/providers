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
  href: https://artifacts.apis.io/levee-medical/security/levee-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levee-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leveemedical.com/
- group: company
  title: ''
  type: Blog
  url: https://leveemedical.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leveemedical.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leveemedical.com/terms/
- group: agent
  href: https://artifacts.apis.io/levee-medical/llms/levee-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levee-medical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/levee-medical/terms/levee-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/levee-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/levee-medical/privacy/levee-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levee-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/levee-medical/eligibility/levee-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/levee-medical-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/levee-medical/data-license/levee-medical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/levee-medical-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Levee Medical manufactures a single investigational bioabsorbable implant (the Voro Urologic Scaffold) and its entire web presence is a five-page WordPress marketing and clinical-trial site — there is no developer subdomain (api./developer./docs./status.leveemedical.com are all NXDOMAIN) and the only machine-readable endpoint on the domain is the default WordPress core REST API at /wp-json/, which is CMS scaffolding rather than a product API.
  evidence:
  - status: 404
    url: https://leveemedical.com/openapi.json
  - status: 404
    url: https://leveemedical.com/.well-known/agent-card.json
  - status: 404
    url: https://leveemedical.com/llms.txt
  - status: 200
    url: https://leveemedical.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'Levee Medical, Inc. is a privately held, clinical-stage medical device company headquartered in Durham, North Carolina, developing the Voro Urologic Scaffold — a bioabsorbable implant designed to support and stabilize the bladder neck and urethra following radical prostatectomy, in order to accelerate the return of continence and reduce the risk of chronic post-prostatectomy urinary incontinence. The device is investigational, is not approved for commercial sale, and is being evaluated in the FDA-approved ARID II IDE multicenter randomized pivotal trial. The company was founded in 2018 and has raised Series A and Series B financing. Levee Medical is a physical medical device manufacturer: it publishes no public API, developer portal, SDK, or machine-readable specification, and its only web surface is a WordPress marketing and clinical-trial site.'
image: https://leveemedical.com/wp-content/uploads/2024/09/open-graph-image.png
layout: provider
modified: '2026-08-25'
name: Levee Medical
nav: Providers
network: true
overview: 'Levee Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Technology, and Urology.


  Levee Medical''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levee-medical/levee-medical-2026-09-02T150243.png
security:
- kind: domain-security
  name: Levee Medical Domain Security
  slug: levee-medical-domain-security
  summary_line: TLSv1.3
slug: levee-medical
tags:
- Company
- Medical Devices
- Healthcare
- Medical Technology
- Urology
- Prostate Cancer
- Clinical Trials
- Implantable Devices
website: https://leveemedical.com/
---
