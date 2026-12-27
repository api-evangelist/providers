---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FreshContext API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: FreshContext API
  slug: freshcontext-dev-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/freshcontext-dev/rules/freshcontext-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/freshcontext-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/freshcontext-dev/vocabulary/freshcontext-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freshcontext-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freshcontext-dev/conformance/freshcontext-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freshcontext-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freshcontext-dev/llms/freshcontext-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshcontext-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/freshcontext-dev/mcp/freshcontext-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freshcontext-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/freshcontext-dev/hosts/freshcontext-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freshcontext-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/freshcontext-dev/vendors/freshcontext-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freshcontext-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freshcontext.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://freshcontext.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freshcontext.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://freshcontext.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/PrinceGabriel-lgtm/freshcontext-mcp/blob/main/docs/VERIFYING.md
- group: auth
  href: https://artifacts.apis.io/freshcontext-dev/security/freshcontext-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freshcontext-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freshcontext-dev/security/freshcontext-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshcontext-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freshcontext.dev/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.freshcontext.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FreshContext provides context integrity solutions for AI workflows, ensuring that the data entering AI-assisted processes remains appropriate and reliable for the specific tasks. The platform offers tools to evaluate, monitor, and maintain context quality, helping organizations trust AI outputs and mitigate risks associated with unsuitable or degraded input data.
image: https://freshcontext.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.freshcontext.dev.
  name: FreshContext MCP Server
  slug: freshcontext-dev-mcp-yml
modified: '2026-11-08'
name: FreshContext
nav: Providers
network: true
overview: 'FreshContext is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI workflow, Context Integrity, and Integration.


  The FreshContext catalog on APIs.io includes 1 Spectral governance ruleset.


  FreshContext''s developer surface includes pricing, documentation, and 13 more developer resources.'
plans:
- name: FreshContext Plans Pricing
  plan_count: 1
  slug: freshcontext-dev-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: FreshContext API Rules
  rule_count: 28
  severity_counts:
    error: 24
    hint: 0
    info: 2
    warn: 2
  slug: freshcontext-dev-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.8
    catalog_earned_first_party: 8.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 24.1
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freshcontext-dev/freshcontext-dev-2026-12-08T210829.png
security:
- kind: domain-security
  name: FreshContext Domain Security
  slug: freshcontext-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FreshContext Vulnerability Disclosure
  slug: freshcontext-dev-vulnerability-disclosure
  summary_line: no policy recorded
slug: freshcontext-dev
tags:
- AI workflow
- Context Integrity
- Integration
website: https://freshcontext.dev/
---
