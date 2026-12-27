---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: half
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Foliyo provides AI‑generated reports, proposals and presentations via a web platform. Documentation is hosted at docs.foliyo.io. No public base URL was identified.
  name: Foliyo API
  slug: foliyo-api
- description: 'Foliyo API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Foliyo API
  slug: foliyo-io-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/foliyo-io/plans/foliyo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foliyo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foliyo-io/rules/foliyo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/foliyo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/foliyo-io/vocabulary/foliyo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foliyo-io-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/foliyo-io/cli/foliyo-io-cli.yml
  title: ''
  type: CLI
  url: cli/foliyo-io-cli.yml
- group: design
  href: https://artifacts.apis.io/foliyo-io/conformance/foliyo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foliyo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foliyo-io/llms/foliyo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foliyo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/foliyo-io/well-known/foliyo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foliyo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/foliyo-io/hosts/foliyo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foliyo-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foliyo.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.foliyo.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.foliyo.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foliyo.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://foliyo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://foliyo.io/login
- group: company
  title: ''
  type: Blog
  url: https://blog.foliyo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.foliyo.io/
- group: auth
  href: https://artifacts.apis.io/foliyo-io/security/foliyo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foliyo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foliyo.io/
coverage:
  checked: '2026-11-08'
  detail: Documentation at https://docs.foliyo.io renders a JavaScript SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.foliyo.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Foliyo provides AI‑generated reports, proposals and presentations as branded, shareable web pages. Users can connect their AI tools via MCP or CLI, control access with PINs, update content via a single link, and track engagement. The platform offers a free tier and paid plans for teams, emphasizing privacy, branding, and seamless client delivery.
image: https://foliyo.io/og-default.png
layout: provider
modified: '2026-11-08'
name: Foliyo
nav: Providers
network: true
overview: 'Foliyo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Reports, Proposals, Branding, and Software-as-a-Service.


  The Foliyo catalog on APIs.io includes 1 Spectral governance ruleset.


  Foliyo''s developer surface includes CLI, support, pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Foliyo Plans Pricing
  plan_count: 2
  slug: foliyo-io-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Foliyo API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: foliyo-io-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 29.9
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foliyo-io/foliyo-io-2026-12-08T210331.png
security:
- kind: domain-security
  name: Foliyo Domain Security
  slug: foliyo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foliyo-io
tags:
- Artificial Intelligence
- Reports
- Proposals
- Branding
- Software-as-a-Service
website: https://foliyo.io/
---
