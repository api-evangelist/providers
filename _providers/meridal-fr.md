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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/meridal-fr/llms/meridal-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meridal-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/meridal-fr/well-known/meridal-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meridal-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/meridal-fr/hosts/meridal-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meridal-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/meridal-fr/vendors/meridal-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meridal-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meridal-fr/security/meridal-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meridal-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meridal.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://meridal.fr/apprendre/
- group: start
  title: ''
  type: GettingStarted
  url: https://meridal.fr/methode/
- group: commercial
  title: ''
  type: Pricing
  url: https://meridal.fr/offre/
- group: operate
  title: ''
  type: Contact
  url: https://meridal.fr/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meridal.fr/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meridal.fr/confidentialite/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found; only an MCP endpoint requiring POST is available.
  evidence:
  - status: 405
    url: https://meridal.fr/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Meridal provides AI consulting, implementation, and training services for small and medium-sized enterprises in France. They help businesses identify time‑wasting tasks, deploy suitable tools from Microsoft, Google, or custom solutions, and train teams for ongoing use. Services include diagnostics, tailored AI tool integration, and continuous support, with transparent pricing starting at €1,100 per project. The company emphasizes data privacy and compliance with European regulations.
image: https://meridal.fr/partage/accueil.jpg
layout: provider
modified: '2026-11-18'
name: Meridal
nav: Providers
network: true
overview: 'Meridal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Microsoft, and Google.


  Meridal''s developer surface includes documentation, getting-started guide, pricing, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meridal-fr/meridal-fr-2026-12-08T230807.png
security:
- kind: domain-security
  name: Meridal Domain Security
  slug: meridal-fr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: meridal-fr
tags:
- Artificial Intelligence
- Microsoft
- Google
website: https://meridal.fr/
---
