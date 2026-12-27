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
  href: https://artifacts.apis.io/onelook2/hosts/onelook2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onelook2-hosts.yml
- group: other
  href: https://artifacts.apis.io/onelook2/vendors/onelook2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onelook2-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onelook2/security/onelook2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onelook2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onelook.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host https://api.onelook.com (all probed paths returned 404).
  evidence:
  - status: 404
    url: https://api.onelook.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OneLook is a long‑standing online dictionary and thesaurus service that aggregates millions of word entries from dozens of sources. Founded in 1996, it offers a reverse‑dictionary search, word definitions, synonyms, quotations, and a public API for developers to integrate word‑lookup capabilities into their applications. The site also hosts word games, a daily word‑of‑the‑day, and provides tools for writers, educators, and language enthusiasts.
image: https://onelook.com/img/onelook2.png
layout: provider
modified: '2026-12-17'
name: OneLook
nav: Providers
network: true
overview: OneLook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dictionaries, Thesaurus, Language Tools, and Education.
random_paper: 9
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneLook Domain Security
  slug: onelook2-domain-security
  summary_line: TLSv1.3
slug: onelook2
tags:
- Dictionaries
- Thesaurus
- Language Tools
- Education
website: https://www.onelook.com
---
