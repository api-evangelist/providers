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
    agentic_access: derived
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
  score: 1.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Deedz Agentic Access
  operation_count: 1
  slug: deedz-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Autocompletion of French companies, directors and trademarks.
  name: Deedz Autocomplete API
  slug: deedz-autocomplete-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/deedz/agentic-access/deedz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deedz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/deedz/rules/deedz-rules.yml
  title: ''
  type: Spectral
  url: rules/deedz-rules.yml
- group: design
  href: https://artifacts.apis.io/deedz/conformance/deedz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deedz-conformance.yml
- group: other
  href: https://artifacts.apis.io/deedz/hosts/deedz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deedz-hosts.yml
- group: other
  href: https://artifacts.apis.io/deedz/vendors/deedz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deedz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deedz.fr/mentions-legales
- group: auth
  href: https://artifacts.apis.io/deedz/security/deedz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deedz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deedz.fr
- group: docs
  title: ''
  type: Documentation
  url: https://www.deedz.fr/developpeurs
- group: docs
  title: ''
  type: APIReference
  url: https://www.deedz.fr/developpeurs
- group: docs
  title: ''
  type: OpenAPI
  url: https://www.deedz.fr/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deedz.fr/politique-de-confidentialite
created: '2026-11-25'
description: Deedz provides an autocomplete API for French companies, directors, and trademarks. It allows searching by company name, SIREN, SIRET, and director details, returning structured data to integrate into applications. The service is hosted at deedz.fr and offers a public OpenAPI 3.1 specification for developers.
image: https://www.deedz.fr/og.png?v=09a7c1fc3a-4
layout: provider
modified: '2026-11-25'
name: Deedz
nav: Providers
network: true
overview: 'Deedz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Deedz catalog on APIs.io includes 1 Spectral governance ruleset.


  Deedz''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Deedz API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: deedz-rules
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deedz Domain Security
  slug: deedz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deedz
tags:
- Company
website: https://www.deedz.fr
---
