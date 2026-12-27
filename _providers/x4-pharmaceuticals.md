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
- group: other
  href: https://artifacts.apis.io/x4-pharmaceuticals/hosts/x4-pharmaceuticals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x4-pharmaceuticals-hosts.yml
- group: other
  href: https://artifacts.apis.io/x4-pharmaceuticals/vendors/x4-pharmaceuticals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x4-pharmaceuticals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/x4-pharmaceuticals/security/x4-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x4-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.x4pharma.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.x4pharma.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.x4pharma.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.x4pharma.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.x4pharma.com/compliance-ethics/
- group: commercial
  href: https://artifacts.apis.io/x4-pharmaceuticals/terms/x4-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/x4-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/x4-pharmaceuticals/eligibility/x4-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/x4-pharmaceuticals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/x4-pharmaceuticals/ai-preferences/x4-pharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/x4-pharmaceuticals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/x4-pharmaceuticals/data-license/x4-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/x4-pharmaceuticals-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: X4 Pharmaceuticals is a biotech company with no public developer API.
  evidence:
  - status: 200
    url: https://www.x4pharma.com/
  reason: not-a-software-company
  state: none
created: '2026-10-22'
description: X4 Pharmaceuticals develops and commercializes innovative therapies for rare immune system diseases. It has received U.S. approval for mavorixafor (XOLREMDI®) and is advancing it in a global Phase 3 trial. Headquartered in Boston, Massachusetts, X4 is publicly traded on Nasdaq under the symbol XFOR. The company focuses on patients with unmet needs, delivering progress through its Rare Resolve program.
layout: provider
modified: '2026-10-22'
name: X4 Pharmaceuticals
nav: Providers
network: true
overview: 'X4 Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Rare Disease, and Clinical Trials.


  X4 Pharmaceuticals'' developer surface includes documentation and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/x4-pharmaceuticals/x4-pharmaceuticals-2026-11-03T150252.png
security:
- kind: domain-security
  name: X4 Pharmaceuticals Domain Security
  slug: x4-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: x4-pharmaceuticals
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Rare Disease
- Clinical Trials
website: https://www.x4pharma.com/
---
