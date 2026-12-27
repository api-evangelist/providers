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
  href: https://artifacts.apis.io/adimab/security/adimab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adimab-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/adimab/llms/adimab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adimab-llms.txt
- group: company
  title: ''
  type: Website
  url: https://adimab.com/
- group: company
  title: ''
  type: About
  url: https://adimab.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://adimab.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://adimab.com/careers/open-positions/
- group: operate
  title: ''
  type: PressReleases
  url: https://adimab.com/news-events/press-releases/
- group: other
  title: ''
  type: Events
  url: https://adimab.com/news-events/events/
- group: other
  title: ''
  type: Resources
  url: https://adimab.com/resources/
- group: other
  title: ''
  type: Publications
  url: https://adimab.com/resources/?_resources_type=publications
- group: other
  title: ''
  type: WhitePapers
  url: https://adimab.com/resources/?_resources_type=white-papers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adimab.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adimab.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adimab-llc/
- group: other
  title: ''
  type: Leadership
  url: https://adimab.com/leadership/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/adimab-stock
- group: commercial
  href: https://artifacts.apis.io/adimab/terms/adimab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adimab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adimab/privacy/adimab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adimab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adimab/eligibility/adimab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adimab-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adimab/data-license/adimab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adimab-data-license.yml
created: '2026-08-02'
description: Adimab is a private biotechnology company founded in 2007, headquartered in Lebanon, New Hampshire, with a west coast office in Mountain View, California. It operates a proprietary yeast-based antibody discovery and engineering platform that combines fully human synthetic and immune libraries to generate specific, stable and developable IgGs, heavy-chain antibodies (HCAbs), multispecifics, T-cell engagers and T-cell receptors. Adimab deliberately runs no internal therapeutic pipeline, instead partnering with biopharma companies through funded discovery programs, platform transfer and non-exclusive program deals. The company reports more than 140 industry partnerships since 2009, 675+ therapeutic programs initiated, 90+ clinical programs and 6 commercial products. Adimab publishes no public developer API, SDK, developer portal or machine-readable API contract; its capabilities are delivered as laboratory discovery services and licensed platform transfer under partnership agreements.
image: https://adimab.com/wp-content/uploads/2025/08/ADIMAB_LOGO.svg
layout: provider
modified: '2026-08-02'
name: Adimab
nav: Providers
network: true
overview: Adimab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Antibody Discovery, and Protein Engineering.
random_paper: 6
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.34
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
    developer_ergonomics: 0.0
    discoverability: 58.9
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
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adimab/adimab-2026-08-07T160913.png
security:
- kind: domain-security
  name: Adimab Domain Security
  slug: adimab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adimab
tags:
- Company
- Biotechnology
- Life Sciences
- Antibody Discovery
- Protein Engineering
- Drug Discovery
- Pharmaceuticals
- Research Services
website: https://adimab.com/
---
