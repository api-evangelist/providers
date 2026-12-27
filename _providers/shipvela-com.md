---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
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
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Shipvela provides an AI‑powered website builder and static‑site hosting platform with a CLI for deployment.
  name: Shipvela API
  slug: shipvela-api
- description: 'Shipvela API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Shipvela API
  slug: shipvela-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/shipvela-com/rules/shipvela-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shipvela-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shipvela-com/vocabulary/shipvela-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipvela-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/shipvela-com/cli/shipvela-com-cli.yml
  title: ''
  type: CLI
  url: cli/shipvela-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/shipvela-com/authentication/shipvela-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipvela-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipvela-com/conformance/shipvela-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipvela-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipvela-com/llms/shipvela-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipvela-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shipvela-com/well-known/shipvela-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipvela-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipvela-com/hosts/shipvela-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipvela-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://shipvela.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://shipvela.com/integrations/copilot
- group: auth
  href: https://artifacts.apis.io/shipvela-com/security/shipvela-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipvela-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipvela.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shipvela.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipvela.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipvela.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://shipvela.com/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://shipvela.com/mcp
  - status: 200
    url: https://shipvela.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Shipvela provides an AI‑powered website builder and static‑site hosting platform. Users can describe their business and the AI drafts site copy, images and layout, which can then be edited, previewed and published. The service supports custom domains, HTTPS, integration with GitHub, and offers tiered plans for hobbyists to agencies, including support for React, Vite, Astro and Next.js deployments.
layout: provider
modified: '2026-11-24'
name: Shipvela
nav: Providers
network: true
overview: 'Shipvela is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Static Hosting, Developer Tools, and Cloud Services.


  The Shipvela catalog on APIs.io includes 1 Spectral governance ruleset.


  Shipvela''s developer surface includes CLI, authentication, getting-started guide, documentation, support, and 11 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Shipvela API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: shipvela-com-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 26.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 11.3
    developer_ergonomics: 46.5
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Shipvela Authentication
  slug: shipvela-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Shipvela Domain Security
  slug: shipvela-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipvela-com
tags:
- Artificial Intelligence
- Website Builder
- Static Hosting
- Developer Tools
- Cloud Services
website: https://shipvela.com/
---
