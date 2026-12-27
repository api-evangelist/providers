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
- group: auth
  href: https://artifacts.apis.io/protagonist-therapeutics/security/protagonist-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protagonist-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.protagonist-inc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.protagonist-inc.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.protagonist-inc.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.protagonist-inc.com/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.protagonist-inc.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/protagonist-therapeutics
- group: commercial
  href: https://artifacts.apis.io/protagonist-therapeutics/terms/protagonist-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/protagonist-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/protagonist-therapeutics/privacy/protagonist-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/protagonist-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/protagonist-therapeutics/eligibility/protagonist-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/protagonist-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/protagonist-therapeutics/data-license/protagonist-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/protagonist-therapeutics-data-license.yml
created: '2026-07-17'
description: 'Protagonist Therapeutics, Inc. is a clinical-stage biopharmaceutical company headquartered in Newark, California and founded in 2006. It discovers and develops peptide-based new chemical entities using a proprietary peptide discovery and engineering platform, targeting rare and prevalent diseases with significant unmet medical need. Lead programs include rusfertide, a hepcidin mimetic in Phase 3 for polycythemia vera, and icotrokinra (PN-235), an oral IL-23 receptor antagonist partnered with Johnson & Johnson. The company is publicly traded (Nasdaq: PTGX) following its 2016 IPO. It was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network; enrichment found no public developer API, OpenAPI, SDK, or agent surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/protagonist-therapeutics.png
layout: provider
modified: '2026-07-20'
name: Protagonist Therapeutics
nav: Providers
network: true
overview: 'Protagonist Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Biotechnology, Peptide Therapeutics, and Pharmaceuticals.


  Protagonist Therapeutics'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 10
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
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/protagonist-therapeutics/protagonist-therapeutics-2026-09-02T152220.png
security:
- kind: domain-security
  name: Protagonist Therapeutics Domain Security
  slug: protagonist-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: protagonist-therapeutics
tags:
- Company
- Biopharmaceutical
- Biotechnology
- Peptide Therapeutics
- Pharmaceuticals
- Drug Discovery
- Healthcare
- Life Sciences
website: https://www.protagonist-inc.com/
---
