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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for real‑time alerts and monitoring as documented on the Estiaje documentation site.
  name: Estiaje API
  slug: estiaje-api
- description: 'Estiaje API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Estiaje API
  slug: estiaje-mx-api
artifact_total: 5
asyncapis:
- description: ''
  name: Estiaje Mx Webhooks
  slug: estiaje-mx-webhooks
common:
- group: design
  href: https://artifacts.apis.io/estiaje-mx/rules/estiaje-mx-rules.yml
  title: ''
  type: Spectral
  url: rules/estiaje-mx-rules.yml
- group: design
  href: https://artifacts.apis.io/estiaje-mx/vocabulary/estiaje-mx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/estiaje-mx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/estiaje-mx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/estiaje-mx/asyncapi/estiaje-mx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/estiaje-mx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/estiaje-mx/conformance/estiaje-mx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estiaje-mx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/estiaje-mx/llms/estiaje-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estiaje-mx-llms.txt
- group: agent
  href: https://artifacts.apis.io/estiaje-mx/well-known/estiaje-mx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estiaje-mx-well-known.yml
- group: other
  href: https://artifacts.apis.io/estiaje-mx/hosts/estiaje-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/estiaje-mx-hosts.yml
- group: build
  href: https://artifacts.apis.io/estiaje-mx/packages/estiaje-mx-packages.yml
  title: ''
  type: Packages
  url: packages/estiaje-mx-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@estiaje/sdk
- group: docs
  title: ''
  type: Documentation
  url: https://estiaje.mx/docs
- group: company
  title: ''
  type: Blog
  url: https://estiaje.mx/blog
- group: auth
  href: https://artifacts.apis.io/estiaje-mx/security/estiaje-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estiaje-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estiaje.mx/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://estiaje.mx/mcp
  - status: 200
    url: https://estiaje.mx/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Estiaje provides real‑time alerts for stalled orders and payments in Mexican pesos. It notifies users via phone when a transaction, payment, or message is left incomplete, indicating the amount at risk. The service includes system monitoring and a status page, offering a free starter plan and paid tiers for businesses seeking to reduce financial exposure.
image: https://estiaje.mx/og.png?v=20261007
layout: provider
modified: '2026-11-07'
name: Estiaje
nav: Providers
network: true
overview: 'Estiaje is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Alerts, and Mexico.


  The Estiaje catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Estiaje''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Estiaje API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: estiaje-mx-rules
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 17.8
    developer_ergonomics: 24.9
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/estiaje-mx/estiaje-mx-2026-12-08T204250.png
security:
- kind: domain-security
  name: Estiaje Domain Security
  slug: estiaje-mx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: estiaje-mx
tags:
- Company
- Fintech
- Payments
- Alerts
- Mexico
website: https://estiaje.mx/
---
