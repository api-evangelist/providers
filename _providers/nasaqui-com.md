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
    event_surface_described: verified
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
  score: 34.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Nasaq providing endpoints and MCP tools.
  name: Nasaq API
  slug: nasaq-api
- description: 'Nasaq API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nasaq API
  slug: nasaqui-com-api
artifact_total: 5
asyncapis:
- description: ''
  name: Nasaqui Com Webhooks
  slug: nasaqui-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/nasaqui-com/rules/nasaqui-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nasaqui-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nasaqui-com/vocabulary/nasaqui-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nasaqui-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nasaqui-com/asyncapi/nasaqui-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nasaqui-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/nasaqui-com/cli/nasaqui-com-cli.yml
  title: ''
  type: CLI
  url: cli/nasaqui-com-cli.yml
- group: design
  href: https://artifacts.apis.io/nasaqui-com/conventions/nasaqui-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nasaqui-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nasaqui-com/conformance/nasaqui-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nasaqui-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nasaqui-com/llms/nasaqui-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nasaqui-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nasaqui-com/well-known/nasaqui-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nasaqui-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nasaqui-com/hosts/nasaqui-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nasaqui-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nasaqui-com/vendors/nasaqui-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nasaqui-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.nasaqui.com/components/groups/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nasaqui.com/guides/project-setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nasaqui.com\
- group: auth
  href: https://artifacts.apis.io/nasaqui-com/security/nasaqui-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasaqui-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nasaqui.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nasaqui.com
- group: company
  title: ''
  type: Blog
  url: https://nasaqui.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nasaqui.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nasaqui.com/en/terms
coverage:
  checked: '2026-11-19'
  detail: Documentation exists but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.nasaqui.com/components/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nasaq is a comprehensive design system offering a unified component library for React, Vue, Laravel Blade, and Alpine. It provides over 390 UI components and page templates, supporting both English and Arabic with RTL capabilities. The system includes theming, accessibility, and integration with AI agents via an MCP endpoint, and is open‑source under the MIT license.
image: https://nasaqui.com/brand/og.png
layout: provider
modified: '2026-11-19'
name: Nasaq
nav: Providers
network: true
overview: 'Nasaq is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Design Systems, UI Components, Open Source, React, and Vue.


  The Nasaq catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nasaq''s developer surface includes CLI, pricing, getting-started guide, documentation, engineering blog, and 14 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Nasaq API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: nasaqui-com-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 19.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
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
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nasaq Domain Security
  slug: nasaqui-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nasaqui-com
tags:
- Design Systems
- UI Components
- Open Source
- React
- Vue
- Laravel
website: https://nasaqui.com/
---
