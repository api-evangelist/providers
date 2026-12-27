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
- group: agent
  href: https://artifacts.apis.io/openlmnp-fr/llms/openlmnp-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openlmnp-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/openlmnp-fr/hosts/openlmnp-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openlmnp-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/openlmnp-fr/vendors/openlmnp-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openlmnp-fr-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.openlmnp.fr/login
- group: auth
  href: https://artifacts.apis.io/openlmnp-fr/security/openlmnp-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlmnp-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openlmnp.fr/
- group: company
  title: ''
  type: Blog
  url: https://openlmnp.fr/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://openlmnp.fr/tarifs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openlmnp.fr/confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openlmnp.fr/mentions-legales
coverage:
  checked: '2026-11-20'
  detail: The provider only offers an MCP endpoint returning 405 to GET, with no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 405
    url: https://app.openlmnp.fr/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OpenLMNP provides free and open‑source accounting software for French furnished‑rental (LMNP) owners, supporting both micro‑BIC and real‑regime tax calculations. The platform offers a self‑hosted Docker version and a cloud‑hosted Pro tier (9 €/month), with AI‑assisted receipt processing, automated fiscal updates, and export of required tax forms. It aims to replace proprietary paid tools with transparent, community‑driven code (AGPL‑v3) and integrates with Airbnb data imports.
image: https://openlmnp.fr/og-image.png
layout: provider
modified: '2026-11-19'
name: OpenLMNP
nav: Providers
network: true
overview: 'OpenLMNP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Real Estate, Open Source, French, and Tax Software.


  OpenLMNP''s developer surface includes engineering blog, pricing, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenLMNP Domain Security
  slug: openlmnp-fr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openlmnp-fr
tags:
- Accounting
- Real Estate
- Open Source
- French
- Tax Software
website: https://openlmnp.fr/
---
