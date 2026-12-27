---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Faultline API provides monitoring and incident management endpoints as documented.
  name: Faultline API
  slug: faultline-api
- baseURL: https://api.fltln.io
  baseurl_source: declared
  description: 'Faultline API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Faultline API
  slug: fltln-io-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/fltln-io/capabilities/fltln-io-capability-edges.yml
  title: Faultline Business Capability Map
  type: CapabilityMap
  url: capabilities/fltln-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fltln-io/plans/fltln-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fltln-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fltln-io/rules/fltln-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fltln-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fltln-io/vocabulary/fltln-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fltln-io-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/fltln-io/cli/fltln-io-cli.yml
  title: ''
  type: CLI
  url: cli/fltln-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/fltln-io/authentication/fltln-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fltln-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fltln-io/conformance/fltln-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fltln-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fltln-io/llms/fltln-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fltln-io-llms.txt
- group: other
  href: https://artifacts.apis.io/fltln-io/hosts/fltln-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fltln-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fltln-io/vendors/fltln-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fltln-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fltln-io/security/fltln-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fltln-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fltln.io/
- group: company
  title: ''
  type: Blog
  url: https://fltln.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://fltln.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fltln.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://fltln.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fltln.io/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://fltln.io/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fltln.io/terms
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are served via JavaScript redirects and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 308
    url: https://fltln.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Faultline provides monitoring for HTTP endpoints, Docker, ECS, cron jobs, and queues. It opens incidents, pages on‑call responders, runs runbooks, and answers AI agents via its MCP. The platform offers a comprehensive observability suite with customizable alerts, integrations, and a developer-friendly API for automating monitoring workflows across cloud and on‑premise environments.
image: https://fltln.io/fltlnlogo.png
layout: provider
modified: '2026-11-08'
name: Faultline
nav: Providers
network: true
overview: 'Faultline is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, SRE Tools, and AIOps.


  The Faultline catalog on APIs.io includes 1 Spectral governance ruleset.


  Faultline''s developer surface includes CLI, authentication, engineering blog, documentation, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: Faultline Plans Pricing
  plan_count: 4
  slug: fltln-io-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Faultline API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: fltln-io-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fltln-io/fltln-io-2026-12-08T210117.png
security:
- kind: authentication
  name: Faultline Authentication
  slug: fltln-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Faultline Domain Security
  slug: fltln-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fltln-io
tags:
- Monitoring
- SRE Tools
- AIOps
website: https://fltln.io/
---
