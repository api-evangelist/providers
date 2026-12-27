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
  url: https://grail.com/feed/
- group: company
  title: ''
  type: Website
  url: https://grail.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grailbio
- group: company
  title: ''
  type: Blog
  url: https://grail.com/news-center/
- group: operate
  title: ''
  type: Support
  url: https://grail.com/get-in-touch/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grail.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grail.com/privacy-notices/
- group: auth
  href: https://artifacts.apis.io/grail/security/grail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grail-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/grail/terms/grail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grail/eligibility/grail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grail/ai-preferences/grail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grail-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grail/data-license/grail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grail-data-license.yml
created: '2026-07-17'
description: GRAIL, Inc. is a healthcare company headquartered in Menlo Park, California, focused on detecting cancer early, when it can be cured. Its flagship product, the Galleri multi-cancer early detection (MCED) test, uses a single blood draw and methylation-based genomic sequencing to screen for a signal shared across more than 50 types of cancer, many of which lack any recommended screening today. GRAIL runs large clinical programs including the PATHFINDER, PATHFINDER 2, and NHS-Galleri studies, and distributes Galleri through health plans, employers, and partners such as Quest Diagnostics and Junction. GRAIL is a portfolio company of investors including GV and SV Angel. It does not publish a first-party public developer API; programmatic access to Galleri ordering is offered through third-party diagnostic infrastructure partners.
image: https://grail.com/wp-content/uploads/2021/03/GRAIL-logo.png
layout: provider
modified: '2026-10-06'
name: Grail
nav: Providers
network: true
overview: 'Grail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Cancer Detection, and Diagnostics.


  Grail''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grail/grail-2026-07-25T220212.png
security:
- kind: domain-security
  name: Grail Domain Security
  slug: grail-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: grail
tags:
- Company
- Life Sciences
- Healthcare
- Cancer Detection
- Diagnostics
- Genomics
- Multi-Cancer Early Detection
- Bioinformatics
website: https://grail.com/
---
