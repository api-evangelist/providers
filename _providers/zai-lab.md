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
  url: https://www.zailaboratory.com/press/feed/
- group: auth
  href: https://artifacts.apis.io/zai-lab/security/zai-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zai-lab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zailaboratory.com
- group: company
  title: ''
  type: About
  url: https://www.zailaboratory.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.zailaboratory.com/press/
- group: operate
  title: ''
  type: Support
  url: https://www.zailaboratory.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zailaboratory.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zailaboratory.com/zai-lab-limited-global-privacy-notice/
- group: commercial
  href: https://artifacts.apis.io/zai-lab/terms/zai-lab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zai-lab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zai-lab/privacy/zai-lab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zai-lab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zai-lab/eligibility/zai-lab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zai-lab-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zai-lab/data-license/zai-lab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zai-lab-data-license.yml
created: '2026-07-17'
description: Zai Lab is an innovative, research-based, commercial-stage biopharmaceutical company based in China and the United States, founded in 2014 with headquarters in Cambridge, Massachusetts and Shanghai. The company discovers, develops, and commercializes transformative medicines for conditions with significant unmet patient needs across oncology, immunology, neuroscience, and infectious disease. As a fully integrated biopharma, Zai Lab spans early-stage discovery through development, regulatory approval, manufacturing, and commercialization. It was surfaced in the API Evangelist network as a portfolio company of HongShan and Qiming Venture Partners. Zai Lab publishes a corporate and investor web presence but exposes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zai-lab.png
layout: provider
modified: '2026-10-06'
name: Zai Lab
nav: Providers
network: true
overview: 'Zai Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biopharmaceutical, Oncology, and Immunology.


  Zai Lab''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 9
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.4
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
screenshot: https://apis.io/screenshots/zai-lab/zai-lab-2026-09-02T171435.png
security:
- kind: domain-security
  name: Zai Lab Domain Security
  slug: zai-lab-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zai-lab
tags:
- Company
- Healthcare
- Biopharmaceutical
- Oncology
- Immunology
- Neuroscience
- Infectious Disease
- Pharmaceuticals
website: https://www.zailaboratory.com
---
