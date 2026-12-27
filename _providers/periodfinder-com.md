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
- description: PeriodFinder provides data on period underwear sizing, absorbency, and product comparisons via its public website guides.
  name: PeriodFinder API
  slug: periodfinder-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/periodfinder-com/llms/periodfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/periodfinder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/periodfinder-com/hosts/periodfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/periodfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/periodfinder-com/vendors/periodfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/periodfinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.periodfinder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.periodfinder.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.periodfinder.com/guides
- group: auth
  href: https://artifacts.apis.io/periodfinder-com/security/periodfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/periodfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.periodfinder.com/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the provider's documented hosts.
  evidence:
  - status: 0
    url: https://api.periodfinder.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PeriodFinder provides a comprehensive translation of period underwear sizes and absorbency across all major brands. By entering a single hip measurement, users receive size and absorbency information for each brand, helping them choose the right product without guesswork. The platform offers detailed guides, safety information, and a data-driven catalog, aiming to simplify period product selection and improve user confidence.
image: https://www.periodfinder.com/opengraph-image?fd051f3b5e8a1391
layout: provider
modified: '2026-11-20'
name: PeriodFinder
nav: Providers
network: true
overview: 'PeriodFinder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Period Underwear, Sizing, Absorbency, and Data Catalog.


  PeriodFinder''s developer surface includes documentation and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PeriodFinder Domain Security
  slug: periodfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: periodfinder-com
tags:
- Period Underwear
- Sizing
- Absorbency
- Data Catalog
website: https://www.periodfinder.com/
---
