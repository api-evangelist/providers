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
  href: https://artifacts.apis.io/antengene/security/antengene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antengene-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antengene.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antengene.com/about.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antengene.com/about.html
- group: company
  title: Newsroom
  type: Blog
  url: https://antengene.com/news.html
- group: commercial
  href: https://artifacts.apis.io/antengene/terms/antengene-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antengene-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antengene/privacy/antengene-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antengene-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/antengene/eligibility/antengene-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/antengene-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/antengene/ai-preferences/antengene-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/antengene-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/antengene/data-license/antengene-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antengene-data-license.yml
created: '2026-07-17'
description: Antengene Corporation is a commercial-stage, R&D-driven global biopharmaceutical company focused on discovering, developing, and commercializing first-in-class and best-in-class therapies for the treatment of hematologic malignancies and solid tumors. Headquartered in Shanghai with a global footprint across the Asia Pacific region and beyond, Antengene's marketed product XPOVIO (selinexor) and a pipeline of oncology assets such as the Claudin 18.2 antibody-drug conjugate ATG-022 and the CD73 inhibitor ATG-037 target unmet needs in cancer care. Antengene operates in the life sciences sector and does not currently publish a public developer API, SDK, or developer portal; this profile was surfaced as a portfolio company of Qiming Venture Partners and captured in the API Evangelist network for company intelligence and enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/antengene.png
layout: provider
modified: '2026-07-17'
name: antengene
nav: Providers
network: true
overview: 'antengene is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Oncology, Pharmaceuticals, and Healthcare.


  antengene''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/antengene/antengene-2026-07-25T200416.png
security:
- kind: domain-security
  name: antengene Domain Security
  slug: antengene-domain-security
  summary_line: TLSv1.3 · HSTS
slug: antengene
tags:
- Company
- Biopharmaceutical
- Oncology
- Pharmaceuticals
- Healthcare
- Life Sciences
- Drug Development
website: https://antengene.com
---
