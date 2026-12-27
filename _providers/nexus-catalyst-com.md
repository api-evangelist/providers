---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- baseURL: https://mcp.nexus-catalyst.com
  baseurl_source: declared
  description: 'Nexus-Catalyst API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nexus-Catalyst API
  slug: nexus-catalyst-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nexus-catalyst-com/plans/nexus-catalyst-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexus-catalyst-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexus-catalyst-com/rules/nexus-catalyst-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nexus-catalyst-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nexus-catalyst-com/vocabulary/nexus-catalyst-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexus-catalyst-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/nexus-catalyst-com/cli/nexus-catalyst-com-cli.yml
  title: ''
  type: CLI
  url: cli/nexus-catalyst-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/nexus-catalyst-com/changelog/nexus-catalyst-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexus-catalyst-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nexus-catalyst-com/authentication/nexus-catalyst-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexus-catalyst-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexus-catalyst-com/conformance/nexus-catalyst-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexus-catalyst-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexus-catalyst-com/llms/nexus-catalyst-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexus-catalyst-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexus-catalyst-com/well-known/nexus-catalyst-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexus-catalyst-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexus-catalyst-com/hosts/nexus-catalyst-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexus-catalyst-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexus-catalyst-com/vendors/nexus-catalyst-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexus-catalyst-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nexus-catalyst-com/packages/nexus-catalyst-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nexus-catalyst-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nexus-catalyst-com/packages/nexus-catalyst-com-packages.yml
  title: ''
  type: Packages
  url: packages/nexus-catalyst-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexus-catalyst.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexus-catalyst.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nexus-catalyst.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.nexus-catalyst.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nexus-catalyst.com/more/changelog/
- group: company
  title: ''
  type: Blog
  url: https://nexus-catalyst.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexus-catalyst.com/reference/limits/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexus-catalyst.com/getting-started/quick-start/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexus-catalyst.com/
- group: auth
  href: https://artifacts.apis.io/nexus-catalyst-com/security/nexus-catalyst-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexus-catalyst-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexus-catalyst.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.nexus-catalyst.com/reference/mcp-tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nexus-Catalyst is the unified AI memory platform with MCP protocol integration. It provides a cross‑platform memory and context layer for AI tools such as Claude, ChatGPT, Cursor, enabling persistent, searchable brain across sessions, dynamic personas, and intelligent memory management. The platform aims to give AI applications lasting context and seamless recall of prior interactions, enhancing productivity and user experience.
image: https://nexus-catalyst.com/images/og-default.png
layout: provider
modified: '2026-11-19'
name: Nexus-Catalyst
nav: Providers
network: true
overview: 'Nexus-Catalyst is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Platform, MCP, and Integration.


  The Nexus-Catalyst catalog on APIs.io includes 1 Spectral governance ruleset.


  Nexus-Catalyst''s developer surface includes CLI, changelog, authentication, pricing, engineering blog, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: Nexus-Catalyst Plans Pricing
  plan_count: 3
  slug: nexus-catalyst-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Nexus-Catalyst API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: nexus-catalyst-com-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 38.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nexus-Catalyst Authentication
  slug: nexus-catalyst-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nexus-Catalyst Domain Security
  slug: nexus-catalyst-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nexus-catalyst-com
tags:
- Artificial Intelligence
- Memory
- Platform
- MCP
- Integration
- Company
website: https://nexus-catalyst.com/
---
