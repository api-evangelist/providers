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
  type: BlogRSS
  url: https://www.procyrion.com/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/procyrion/security/procyrion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procyrion-domain-security.yml
- group: design
  href: https://artifacts.apis.io/procyrion/conformance/procyrion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/procyrion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/procyrion/llms/procyrion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/procyrion-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.procyrion.com/
- group: company
  title: ''
  type: Blog
  url: https://www.procyrion.com/news-all
- group: operate
  title: ''
  type: Contact
  url: https://www.procyrion.com/contact
- group: operate
  title: ''
  type: Support
  url: mailto:info@procyrion.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.procyrion.com/disclaimer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/procyrion/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Procyrion
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/procyrion_stock/
- group: commercial
  href: https://artifacts.apis.io/procyrion/terms/procyrion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/procyrion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/procyrion/eligibility/procyrion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/procyrion-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/procyrion/data-license/procyrion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/procyrion-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Procyrion is a clinical-stage medical device manufacturer whose product is a catheter-deployed blood pump, not software; www.procyrion.com is a Webflow marketing site whose sitemap contains no developer, API or documentation path, and api./developer./docs./portal.procyrion.com have no DNS record at all.
  evidence:
  - status: 404
    url: https://www.procyrion.com/openapi.json
  - status: 404
    url: https://www.procyrion.com/.well-known/agent-card.json
  - status: 404
    url: https://www.procyrion.com/llms.txt
  - status: 200
    url: https://www.procyrion.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Procyrion, Inc. is a privately held, clinical-stage medical device company headquartered in Houston, Texas, developing Aortix, a catheter-deployed percutaneous mechanical circulatory support (pMCS) pump. Aortix is placed in the descending thoracic aorta and uses fluid entrainment to unload the heart and increase perfusion to the kidneys, targeting acute decompensated heart failure with diuretic resistance, prevention of acute kidney injury during cardiac surgery, cardiac unloading to limit myocardial infarct size, and longer-term chronic heart failure therapy. The device is under investigation in the DRAIN-HF pivotal IDE trial and is limited by federal law to investigational use; it is not approved for sale in any geography. Procyrion is a medical hardware and clinical company - it publishes no developer program, public API, SDK, or machine-readable API contract.
image: https://cdn.prod.website-files.com/587e5c5029ad9b731046dd9c/63752bc5ff893ac4d4772909_ProcyrionLogo.svg
layout: provider
modified: '2026-10-06'
name: Procyrion
nav: Providers
network: true
overview: 'Procyrion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Heart Failure.


  Procyrion''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 9.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/procyrion/procyrion-2026-09-02T152112.png
security:
- kind: domain-security
  name: Procyrion Domain Security
  slug: procyrion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: procyrion
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Heart Failure
- Mechanical Circulatory Support
- Medical Technology
- Clinical Trials
website: https://www.procyrion.com/
---
