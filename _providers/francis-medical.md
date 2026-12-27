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
  href: https://artifacts.apis.io/francis-medical/security/francis-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/francis-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.francismedical.com/
- group: company
  title: ''
  type: About
  url: https://www.francismedical.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.francismedical.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.francismedical.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.francismedical.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.francismedical.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.francismedical.com/terms-and-conditions/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.francismedical.com/cookie-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.francismedical.com/product-security/
- group: company
  title: ''
  type: Careers
  url: https://www.francismedical.com/careers/
- group: other
  title: ''
  type: Leadership
  url: https://www.francismedical.com/leadership/
- group: other
  title: ''
  type: InstructionsForUse
  url: https://www.francismedical.com/emanual/
- group: other
  title: ''
  type: Locator
  url: https://www.francismedical.com/physician-locator/
- group: other
  title: ''
  type: Evidence
  url: https://www.francismedical.com/evidence/
- group: other
  title: ''
  type: Reimbursement
  url: https://www.francismedical.com/reimbursement/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.nasdaqprivatemarket.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/francis-medical
- group: other
  title: ''
  type: Product
  url: https://www.francismedical.com/vanquish/
- group: auth
  href: https://artifacts.apis.io/francis-medical/security/francis-medical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/francis-medical-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/francis-medical/llms/francis-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/francis-medical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/francis-medical/terms/francis-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/francis-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/francis-medical/privacy/francis-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/francis-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/francis-medical/eligibility/francis-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/francis-medical-eligibility.yml
coverage:
  checked: '2026-08-16'
  detail: Francis Medical's own Product Security page states that "our current product offerings do not include network-connected components" — the Vanquish Water Vapor Ablation System is a capital console and single-use catheter operated at the bedside, so there is no developer portal, no api./developer./docs./portal. hostname in DNS, and the only machine-readable JSON on the host is the marketing site's stock WordPress core REST API at /wp-json/.
  evidence:
  - status: 200
    url: https://www.francismedical.com/product-security/
  - status: 404
    url: https://www.francismedical.com/openapi.json
  - status: 404
    url: https://www.francismedical.com/swagger.json
  - status: 404
    url: https://www.francismedical.com/graphql
  - status: 404
    url: https://www.francismedical.com/llms.txt
  - status: 404
    url: https://www.francismedical.com/.well-known/agent-card.json
  - status: 404
    url: https://www.francismedical.com/.well-known/agent.json
  - status: 404
    url: https://www.francismedical.com/.well-known/security.txt
  - status: 200
    url: https://www.francismedical.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: Francis Medical is a privately held medical device company headquartered in Maple Grove, Minnesota, founded in 2018 by Michael Hoey and named for his father, who died of prostate cancer in 1991. It develops the Vanquish Water Vapor Ablation System, a transurethral outpatient platform that ablates targeted prostate tissue using the thermal energy stored in sterile water vapor delivered in short bursts through a catheter, with the aim of treating localized disease while avoiding the incontinence and sexual dysfunction associated with radical prostatectomy and radiation. The company received FDA Breakthrough Device Designation in 2023 and 510(k) clearance for prostate tissue ablation in December 2025, and it is running the VAPOR 1 and VAPOR 2 clinical studies alongside a long-term registry; it has signalled intent to extend the same water vapor platform to bladder and kidney cancer. Francis Medical has raised roughly $160 million to date, including an $80 million Series C in January
  2025 co-led by Solas BioVentures and Arboretum Ventures, with earlier participation from Coloplast. It is led by president and CEO Mike Kujak. Francis Medical publishes a physician locator, an electronic instructions-for-use (eIFU) library and a coordinated vulnerability disclosure policy for its devices and embedded software, but operates no public developer program, API documentation, or machine-readable API contract.
image: https://www.francismedical.com/wp-content/uploads/2025/08/Vanquish_Stacked_RGB-1.png
layout: provider
modified: '2026-08-16'
name: Francis Medical
nav: Providers
network: true
overview: 'Francis Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Oncology, and Urology.


  Francis Medical''s developer surface includes engineering blog, support, FAQ, and 21 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/francis-medical/francis-medical-2026-09-02T145543.png
security:
- kind: domain-security
  name: Francis Medical Domain Security
  slug: francis-medical-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Francis Medical Vulnerability Disclosure
  slug: francis-medical-vulnerability-disclosure
  summary_line: no policy recorded
slug: francis-medical
tags:
- Company
- Healthcare
- Medical Devices
- Oncology
- Urology
- Prostate Cancer
- Surgery
- Ablation
- Clinical Trials
- Minimally Invasive
website: https://www.francismedical.com/
---
