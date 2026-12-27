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
api_count: 2
apis:
- description: Provides endpoints to query library recommendations, compare repositories, and retrieve scoring information. Details are in the documentation page.
  name: whichlib API
  slug: whichlib-api
- baseURL: https://whichlib.com
  baseurl_source: declared
  description: whichlib API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: whichlib API
  slug: whichlib-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/whichlib-com/rules/whichlib-com-rules.yml
  title: ''
  type: Spectral
  url: rules/whichlib-com-rules.yml
- group: design
  href: https://artifacts.apis.io/whichlib-com/vocabulary/whichlib-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whichlib-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/whichlib-com/conformance/whichlib-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whichlib-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whichlib-com/llms/whichlib-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whichlib-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/whichlib-com/mcp/whichlib-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whichlib-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/whichlib-com/hosts/whichlib-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whichlib-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/whichlib-com/vendors/whichlib-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whichlib-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/whichlib-com/packages/whichlib-com-packages.yml
  title: ''
  type: SDKs
  url: packages/whichlib-com-packages.yml
- group: build
  href: https://artifacts.apis.io/whichlib-com/packages/whichlib-com-packages.yml
  title: ''
  type: Packages
  url: packages/whichlib-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/josifb/whichlib/blob/main/PRIVACY.md
- group: auth
  href: https://artifacts.apis.io/whichlib-com/security/whichlib-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whichlib-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whichlib.com/
- group: docs
  title: ''
  type: Documentation
  url: https://whichlib.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://whichlib.com/pricing/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/josifb/whichlib
coverage:
  checked: '2026-11-28'
  detail: Documentation is available at https://whichlib.com/docs/ but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://whichlib.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: whichlib is a web service that helps coding agents and developers pick the best library dependencies for their projects. It scans public repositories like GitHub, evaluates libraries based on momentum, maintenance, adoption, licensing, and provides a transparent scoring system. Users can query the service via a simple HTTP API or integrate it into tools such as Claude, VS Code, and Cursor. The platform offers a free tier with 50 calls per day and paid plans for higher limits, with options to use personal GitHub tokens for unlimited usage. It aims to streamline dependency selection, improve code quality, and reduce security risks by recommending well-maintained, popular libraries.
image: https://whichlib.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at whichlib.com.
  name: whichlib MCP Server
  slug: whichlib-com-mcp-yml
modified: '2026-11-28'
name: whichlib
nav: Providers
network: true
overview: 'whichlib is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Dependency, Artificial Intelligence, Developer Tools, Open Source, and Web Service.


  The whichlib catalog on APIs.io includes 1 Spectral governance ruleset.


  whichlib''s developer surface includes documentation, pricing, and 13 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: whichlib API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: whichlib-com-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 19.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: whichlib Domain Security
  slug: whichlib-com-domain-security
  summary_line: TLSv1.3
slug: whichlib-com
tags:
- Dependency
- Artificial Intelligence
- Developer Tools
- Open Source
- Web Service
website: https://whichlib.com/
---
