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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Troth platform.
  name: Troth API
  slug: troth-api
- baseURL: https://mcp.troth.dev
  baseurl_source: declared
  description: Troth API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Troth API
  slug: usejig-dev-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/usejig-dev/plans/usejig-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usejig-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usejig-dev/rules/usejig-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/usejig-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/usejig-dev/vocabulary/usejig-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usejig-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usejig-dev/conformance/usejig-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usejig-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usejig-dev/well-known/usejig-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usejig-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/usejig-dev/hosts/usejig-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usejig-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/usejig-dev/vendors/usejig-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usejig-dev-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.troth.dev/reference/cli/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.troth.dev/getting-started/
- group: auth
  href: https://artifacts.apis.io/usejig-dev/security/usejig-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usejig-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://troth.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.troth.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://troth.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://troth.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://troth.dev/terms
coverage:
  checked: '2026-11-27'
  detail: Docs are served as a JavaScript-rendered site, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.troth.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Trojan (Troth) provides a structural map of codebases, enabling AI agents to understand project architecture, generate tasks, and verify implementations. It offers a CLI, MCP server integration, and hosted platform for managing specs, tasks, and audits. Users can start free, upgrade for unlimited projects, and export data in YAML/JSON. The service emphasizes transparent AI-driven development workflows and supports integration with Claude.ai, Cursor, and other agents.
image: https://troth.dev/og-image.png
layout: provider
modified: '2026-11-27'
name: Troth
nav: Providers
network: true
overview: 'Troth is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Troth catalog on APIs.io includes 1 Spectral governance ruleset.


  Troth''s developer surface includes API reference, getting-started guide, documentation, pricing, and 11 more developer resources.'
plans:
- name: Troth Plans Pricing
  plan_count: 2
  slug: usejig-dev-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Troth API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: usejig-dev-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.8
    catalog_earned_first_party: 8.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Troth Domain Security
  slug: usejig-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: usejig-dev
tags:
- Company
website: https://troth.dev/
---
