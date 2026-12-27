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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenPlanr provides a schema-driven planning API documented at the reference spec page.
  name: OpenPlanr API
  slug: openplanr-api
- description: 'OpenPlanr API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OpenPlanr API
  slug: openplanr-dev-api
artifact_total: 6
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://openplanr.dev/docs/get-started/plans-are-files
- group: design
  href: https://artifacts.apis.io/openplanr-dev/rules/openplanr-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/openplanr-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/openplanr-dev/vocabulary/openplanr-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openplanr-dev-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/openplanr-dev/cli/openplanr-dev-cli.yml
  title: ''
  type: CLI
  url: cli/openplanr-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/openplanr-dev/changelog/openplanr-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openplanr-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/openplanr-dev/conformance/openplanr-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openplanr-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openplanr-dev/llms/openplanr-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openplanr-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/openplanr-dev/mcp/openplanr-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openplanr-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openplanr-dev/well-known/openplanr-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openplanr-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/openplanr-dev/hosts/openplanr-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openplanr-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/openplanr-dev/vendors/openplanr-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openplanr-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://openplanr.dev/security
- group: operate
  title: ''
  type: Roadmap
  url: https://openplanr.dev/learn/agentic-engineering/roadmap
- group: start
  title: ''
  type: Login
  url: https://app.openplanr.dev/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://openplanr.dev/docs/changelog
- group: auth
  href: https://artifacts.apis.io/openplanr-dev/security/openplanr-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openplanr-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openplanr-dev/security/openplanr-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openplanr-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openplanr.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://openplanr.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://openplanr.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://openplanr.dev/docs/get-started/install
- group: operate
  title: ''
  type: Support
  url: https://openplanr.dev/learn
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openplanr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openplanr.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openplanr.dev/privacy
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://openplanr.dev/docs/reference/spec-schema
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OpenPlanr provides an open‑source harness that lets agents write, plan, and ship code through a unified CLI and web interface. It offers a marketplace of skills, automated planning, documentation generation, and integration with tools like Linear, GitHub, and Claude. The platform supports hosted services at app.openplanr.dev and open‑source tools that run locally, with a focus on intent‑to‑delivery workflows for development teams.
image: https://openplanr.dev/opengraph-image?1d337249b16d29b3
layout: provider
mcp_servers:
- description: Remote MCP server at openplanr.dev.
  name: OpenPlanr MCP Server
  slug: openplanr-dev-mcp-yml
modified: '2026-11-19'
name: OpenPlanr
nav: Providers
network: true
overview: 'OpenPlanr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, Developer Tools, Automation, CI/CD, and Collaboration.


  The OpenPlanr catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenPlanr''s developer surface includes pricing, CLI, changelog, documentation, API reference, getting-started guide, support, and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: OpenPlanr API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: openplanr-dev-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.78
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
    contract_quality: 11.9
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenPlanr Domain Security
  slug: openplanr-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenPlanr Vulnerability Disclosure
  slug: openplanr-dev-vulnerability-disclosure
  summary_line: no policy recorded
slug: openplanr-dev
tags:
- Open Source
- Developer Tools
- Automation
- CI/CD
- Collaboration
website: https://openplanr.dev/
---
