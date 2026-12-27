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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nuboo Agentic Access
  operation_count: 7
  slug: nuboohub-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Public discovery endpoints for Nuboo's website, blog, API catalog, agent skills, and agent-oriented metadata.
  name: Nuboo Public Discovery API
  slug: nuboo-public-discovery-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/nuboohub-com/agentic-access/nuboohub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuboohub-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nuboohub-com/rules/nuboohub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nuboohub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nuboohub-com/conformance/nuboohub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuboohub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuboohub-com/llms/nuboohub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuboohub-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nuboohub-com/well-known/nuboohub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuboohub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nuboohub-com/hosts/nuboohub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuboohub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuboohub-com/vendors/nuboohub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuboohub-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.nuboohub.com/
- group: docs
  title: ''
  type: APIReference
  url: https://nuboohub.com/docs/api/
- group: auth
  href: https://artifacts.apis.io/nuboohub-com/security/nuboohub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuboohub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuboohub.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.nuboohub.com/
- group: operate
  title: ''
  type: Support
  url: https://nuboohub.com/soporte/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuboohub.com/privacidad/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuboohub.com/terminos/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://nuboohub.com/.well-known/openapi.json
  - status: 401
    url: https://api.nuboohub.com/mcp
  - status: 200
    url: https://nuboohub.com/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: Nuboo (formerly Nuboohub) provides a comprehensive real‑estate ERP platform integrating CRM, inventory, quotation, contract signing, collections, payments and marketplace functionalities. It enables developers, agencies and advisors to manage leads, sales pipelines, financials and post‑sale services in a unified system, with integrations to tools like ActiveCampaign, Stripe, WhatsApp and AI assistants. The platform emphasizes real‑time data, traceability of commissions, and automated workflows for the real‑estate sector.
image: https://nuboohub.com/img/new_hero.webp
layout: provider
modified: '2026-11-19'
name: Nuboo
nav: Providers
network: true
overview: 'Nuboo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, ERP, CRM, Payments, and Integration.


  The Nuboo catalog on APIs.io includes 1 Spectral governance ruleset.


  Nuboo''s developer surface includes documentation, API reference, engineering blog, support, and 11 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Nuboo API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: nuboohub-com-rules
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 17.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nuboo Domain Security
  slug: nuboohub-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nuboohub-com
tags:
- Real Estate
- ERP
- CRM
- Payments
- Integration
website: https://nuboohub.com/
---
