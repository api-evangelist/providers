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
    auth_clarity: false
    cli: na
    consent_identity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: VASTlint Agentic Access
  operation_count: 1
  slug: vastlint-org-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Validate VAST, VMAP, or DAAST XML documents via a REST endpoint.
  name: VASTlint Validation API
  slug: vastlint-validation-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/vastlint-org/agentic-access/vastlint-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vastlint-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vastlint-org/rules/vastlint-org-rules.yml
  title: ''
  type: Spectral
  url: rules/vastlint-org-rules.yml
- group: operate
  href: https://artifacts.apis.io/vastlint-org/changelog/vastlint-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vastlint-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/vastlint-org/conformance/vastlint-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vastlint-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vastlint-org/llms/vastlint-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vastlint-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/vastlint-org/mcp/vastlint-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vastlint-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vastlint-org/well-known/vastlint-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vastlint-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/vastlint-org/hosts/vastlint-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vastlint-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/vastlint-org/vendors/vastlint-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vastlint-org-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/aleksUIX/vastlint/security/advisories/new
- group: commercial
  title: ''
  type: Pricing
  url: https://vastlint.org/docs/vast-examples/pricing-missing-attrs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://vastlint.org/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/vastlint-org/security/vastlint-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vastlint-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vastlint.org/
- group: docs
  title: ''
  type: Documentation
  url: https://vastlint.org/docs/validate-vast-xml/
- group: docs
  title: ''
  type: APIReference
  url: https://vastlint.org/validate/
- group: start
  title: ''
  type: GettingStarted
  url: https://vastlint.org/docs/validate-vast-xml/
- group: operate
  title: ''
  type: Support
  url: https://vastlint.org/guides/
- group: company
  title: ''
  type: Blog
  url: https://vastlint.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aleksUIX/vastlint
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vastlint.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vastlint.org/privacy/
created: '2026-11-27'
description: VASTlint provides an open-source suite of tools for validating, testing, and inspecting VAST (Video Ad Serving Template) XML tags. It offers a web-based validator, CLI, VS Code extensions, and a REST API for programmatic validation, supporting VAST versions up to 4.4, SIMID, VMAP, DAAST, and macro checks. The platform also includes an MCP server for AI‑agent workflows and a gRPC sidecar for high‑performance integration.
image: https://vastlint.org/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at vastlint.org.
  name: VASTlint MCP Server
  slug: vastlint-org-mcp-yml
modified: '2026-11-27'
name: VASTlint
nav: Providers
network: true
overview: 'VASTlint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Advertising, Validation, Open Source, and Tools.


  The VASTlint catalog on APIs.io includes 1 Spectral governance ruleset.


  VASTlint''s developer surface includes changelog, pricing, documentation, API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: VASTlint API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: vastlint-org-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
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
  name: VASTlint Domain Security
  slug: vastlint-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vastlint-org
tags:
- Video
- Advertising
- Validation
- Open Source
- Tools
website: https://vastlint.org/
---
