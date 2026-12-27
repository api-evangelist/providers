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
api_count: 1
apis:
- description: API reference for BloodPanel services
  name: BloodPanel API
  slug: bloodpanel-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bloodpanel-ie/llms/bloodpanel-ie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloodpanel-ie-llms.txt
- group: other
  href: https://artifacts.apis.io/bloodpanel-ie/hosts/bloodpanel-ie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloodpanel-ie-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloodpanel-ie/vendors/bloodpanel-ie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloodpanel-ie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloodpanel-ie/security/bloodpanel-ie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloodpanel-ie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloodpanel.ie/
- group: docs
  title: ''
  type: Documentation
  url: https://bloodpanel.ie/about
- group: operate
  title: ''
  type: Support
  url: https://bloodpanel.ie/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloodpanel.ie/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloodpanel.ie/terms
- group: commercial
  href: https://artifacts.apis.io/bloodpanel-ie/terms/bloodpanel-ie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloodpanel-ie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloodpanel-ie/privacy/bloodpanel-ie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloodpanel-ie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloodpanel-ie/eligibility/bloodpanel-ie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloodpanel-ie-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite API reference page.
  evidence:
  - status: 200
    url: https://bloodpanel.ie/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BloodPanel is an Irish digital health platform that helps users find and compare blood tests across Ireland. It aggregates public listings, shows prices, and guides users to providers. The service includes AI‑assisted chat to suggest suitable tests and locations, while offering privacy‑focused data handling.
layout: provider
modified: '2026-11-02'
name: BloodPanel
nav: Providers
network: true
overview: 'BloodPanel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Ireland, Digital Health, Blood Tests, and Artificial Intelligence.


  BloodPanel''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 12.1
      score: 7.7
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BloodPanel Domain Security
  slug: bloodpanel-ie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bloodpanel-ie
tags:
- Health
- Ireland
- Digital Health
- Blood Tests
- Artificial Intelligence
website: https://bloodpanel.ie/
---
