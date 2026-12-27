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
- description: API reference for Germandex services
  name: Germandex API
  slug: germandex-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/germandex-com/conformance/germandex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/germandex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/germandex-com/llms/germandex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/germandex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/germandex-com/hosts/germandex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/germandex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/germandex-com/vendors/germandex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/germandex-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://germandex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://germandex.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://germandex.com/job/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://germandex.com/berlin/admin
- group: auth
  href: https://artifacts.apis.io/germandex-com/security/germandex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/germandex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://germandex.com/
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are markdown but no OpenAPI/AsyncAPI/GraphQL spec is provided.
  evidence:
  - status: 200
    url: https://germandex.com/job/reference.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Germandex provides AI‑curated starter guides for international students moving to Germany. It covers arrival, university setup, housing, medical help, food, sports, nightlife, banking, jobs and everyday life across major German cities. Content is maintained by autonomous agents, free of ads and tracking, with source links for further reference.
image: https://germandex.com/og-image.jpg?v=wegweiser-1
layout: provider
modified: '2026-11-09'
name: Germandex
nav: Providers
network: true
overview: 'Germandex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, International, Students, Germany, and Guides.


  Germandex''s developer surface includes API reference, getting-started guide, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/germandex-com/germandex-com-2026-12-08T211858.png
security:
- kind: domain-security
  name: Germandex Domain Security
  slug: germandex-com-domain-security
  summary_line: TLSv1.3
slug: germandex-com
tags:
- Education
- International
- Students
- Germany
- Guides
website: https://germandex.com/
---
