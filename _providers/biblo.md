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
- description: Biblo provides a developer portal at https://dev.heybiblo.com/ but no public machine‑readable contract was found.
  name: Biblo API
  slug: biblo-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/biblo/vendors/biblo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biblo-vendors.yml
- group: other
  href: https://artifacts.apis.io/biblo/hosts/biblo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biblo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heybiblo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.heybiblo.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heybiblo.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.heybiblo.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.heybiblo.com/
- group: company
  title: ''
  type: Website
  url: https://www.heybiblo.com/
- group: auth
  href: https://artifacts.apis.io/biblo/security/biblo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biblo-domain-security.yml
coverage:
  checked: '2026-12-10'
  detail: The developer portal at https://dev.heybiblo.com/ serves only a JavaScript‑rendered SPA with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.heybiblo.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Biblo is a technology startup focused on simplifying digital content management for libraries and independent publishers. Their platform offers cloud‑based cataloging, metadata enrichment, and seamless integration with existing library systems, aiming to enhance discoverability and user experience. Backed by Y‑Combinator, Biblo leverages modern APIs to provide scalable solutions for content providers worldwide.
layout: provider
modified: '2026-12-10'
name: Biblo
nav: Providers
network: true
overview: 'Biblo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Library, Publishing, and Content Management.


  Biblo''s developer surface includes support, engineering blog, documentation, and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Biblo Domain Security
  slug: biblo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: biblo
tags:
- Company
- Library
- Publishing
- Content Management
website: https://www.heybiblo.com/
---
