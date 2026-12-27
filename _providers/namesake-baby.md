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
- description: Read‑only public name catalog and guide API providing search, name details, similar names, cultural classification, and baby‑naming guides.
  name: Namesake Public API
  slug: namesake-public-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/namesake-baby/vocabulary/namesake-baby-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namesake-baby-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/namesake-baby/conformance/namesake-baby-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namesake-baby-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namesake-baby/llms/namesake-baby-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namesake-baby-llms.txt
- group: other
  href: https://artifacts.apis.io/namesake-baby/hosts/namesake-baby-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namesake-baby-hosts.yml
- group: other
  href: https://artifacts.apis.io/namesake-baby/vendors/namesake-baby-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namesake-baby-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.namesake.baby/help
- group: start
  title: ''
  type: Login
  url: https://www.namesake.baby/auth/signin
- group: other
  title: ''
  type: Leadership
  url: https://www.namesake.baby/names/tags/leadership
- group: auth
  href: https://artifacts.apis.io/namesake-baby/security/namesake-baby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namesake-baby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.namesake.baby/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.namesake.baby/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.namesake.baby/privacy
created: '2026-11-19'
description: Namesake offers a web‑based baby naming tool that helps parents discover name meanings, origins, popularity trends and supports collaborative decision‑making through tournaments and voting. The platform provides searchable name profiles, curated collections, and guidance resources to simplify the naming process for families worldwide.
image: https://www.namesake.baby/opengraph-image?99386df8ebd6e216
layout: provider
modified: '2026-11-19'
name: Namesake
nav: Providers
network: true
overview: 'Namesake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Baby, Naming, Parenting, Lifestyle, and Web App.


  Namesake''s developer surface includes support and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Namesake Domain Security
  slug: namesake-baby-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: namesake-baby
tags:
- Baby
- Naming
- Parenting
- Lifestyle
- Web App
website: https://www.namesake.baby/
---
