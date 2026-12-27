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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 35.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Midvash API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Midvash API
  slug: midvash-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/midvash-com/rules/midvash-com-rules.yml
  title: ''
  type: Spectral
  url: rules/midvash-com-rules.yml
- group: design
  href: https://artifacts.apis.io/midvash-com/vocabulary/midvash-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/midvash-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/midvash-com/conformance/midvash-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/midvash-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/midvash-com/llms/midvash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/midvash-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/midvash-com/mcp/midvash-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/midvash-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/midvash-com/well-known/midvash-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/midvash-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/midvash-com/hosts/midvash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/midvash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/midvash-com/vendors/midvash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/midvash-com-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://midvash.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://midvash.com/fr/plans-de-lecture
- group: company
  title: ''
  type: Newsroom
  url: https://midvash.com/press
- group: start
  title: ''
  type: Login
  url: https://midvash.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/midvash
- group: company
  title: ''
  type: Blog
  url: https://midvash.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.midvash.com/docs
- group: auth
  href: https://artifacts.apis.io/midvash-com/security/midvash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midvash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://midvash.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.midvash.com
- group: docs
  title: ''
  type: Documentation
  url: https://midvash.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://midvash.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://midvash.com/terms
- group: operate
  title: ''
  type: Support
  url: https://midvash.com/support
created: '2026-11-18'
description: Midvash is an independent devotional study Bible platform offering daily Bible readings, study plans, and a searchable online Bible. It provides a web app, mobile apps for iOS and Android, and a browser extension, all focused on quiet personal reflection and scripture study. The project is run by a single developer with contributions from a small community of translators and volunteers. Midvash collects only minimal data needed for operation and does not sell personal information or display ads.
image: https://midvash.com/brand/og/en.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.midvash.com.
  name: Midvash MCP Server
  slug: midvash-com-mcp-yml
modified: '2026-11-18'
name: Midvash
nav: Providers
network: true
overview: 'Midvash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bible, Devotional, Study, Mobile, and Open Source.


  The Midvash catalog on APIs.io includes 1 Spectral governance ruleset.


  Midvash''s developer surface includes pricing, engineering blog, API reference, documentation, support, and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Midvash API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: midvash-com-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
  name: Midvash Domain Security
  slug: midvash-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: midvash-com
tags:
- Bible
- Devotional
- Study
- Mobile
- Open Source
website: https://midvash.com/
---
