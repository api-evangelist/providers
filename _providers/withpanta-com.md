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
    agentic_access: derived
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
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Panta Agentic Access
  operation_count: 1
  slug: withpanta-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read‑only public API for Swiss job listings and employer data. Provides search endpoints such as /jobs.
  name: Panta API
  slug: panta-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/withpanta-com/agentic-access/withpanta-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/withpanta-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/withpanta-com/rules/withpanta-com-rules.yml
  title: ''
  type: Spectral
  url: rules/withpanta-com-rules.yml
- group: design
  href: https://artifacts.apis.io/withpanta-com/conventions/withpanta-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/withpanta-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/withpanta-com/authentication/withpanta-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withpanta-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/withpanta-com/lifecycle/withpanta-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/withpanta-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/withpanta-com/conformance/withpanta-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withpanta-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withpanta-com/llms/withpanta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withpanta-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/withpanta-com/mcp/withpanta-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/withpanta-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/withpanta-com/well-known/withpanta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withpanta-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/withpanta-com/hosts/withpanta-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withpanta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withpanta-com/vendors/withpanta-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withpanta-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withpanta.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withpanta.com/privacy/
- group: auth
  href: https://artifacts.apis.io/withpanta-com/security/withpanta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withpanta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withpanta.com/
- group: docs
  title: ''
  type: Documentation
  url: https://withpanta.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://withpanta.com/api/v1/openapi.json
- group: start
  title: ''
  type: Quickstart
  url: https://withpanta.com/docs/quickstart/
- group: agent
  title: ''
  type: MCP
  url: https://withpanta.com/mcp
- group: agent
  title: ''
  type: LLMs
  url: https://withpanta.com/llms.txt
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://withpanta.com/mcp
  - status: 200
    url: https://withpanta.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Panta provides an anonymous, read‑only search platform for Swiss‑eligible job listings and employers. Users can browse job postings, view original source links, and access data without creating an account. The service aggregates listings from multiple Swiss job boards, offering filters by role, company, and location, and supplies AI‑assisted résumé drafting tools. It aims to simplify the job‑search process while respecting user privacy, with no personal data stored beyond what is necessary for search functionality.
image: https://withpanta.com/social-card.svg
layout: provider
mcp_servers:
- description: Remote MCP server at withpanta.com.
  name: Panta MCP Server
  slug: withpanta-com-mcp-yml
modified: '2026-12-25'
name: Panta
nav: Providers
network: true
overview: 'Panta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job, Career Assistance, and Job Search API.


  The Panta catalog on APIs.io includes 1 Spectral governance ruleset.


  Panta''s developer surface includes authentication, documentation, API reference, quickstart, and 16 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Panta API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: withpanta-com-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Panta Authentication
  slug: withpanta-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Panta Domain Security
  slug: withpanta-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: withpanta-com
tags:
- Job
- Career Assistance
- Job Search API
website: https://withpanta.com/
---
