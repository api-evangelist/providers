---
access_model:
  confidence: high
  label: Public read-only
  onboarding: unknown
  pricing: free
  public: true
  source:
  - https://croviatrust.com/registry/data/tacet/latest.json
  - https://croviatrust.com/registry/tacet/
  - https://croviatrust.com/llms.txt
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://croviatrust.com/registry/data
  baseurl_source: declared
  description: Public, unauthenticated, read-only JSON surface for TACET, Crovia's hourly Bitcoin-anchored log of AI training-data disclosure. Serves the latest epoch sheet, per-model targets and verdicts, the trust
  name: Crovia Trust Public API
  slug: crovia-trust-public-api
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/croviatrust-com/integrations/croviatrust-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/croviatrust-com-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/croviatrust/countersign/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/croviatrust-com/llms/croviatrust-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/croviatrust-com-llms.txt
- group: build
  href: https://artifacts.apis.io/croviatrust-com/mcp/croviatrust-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/croviatrust-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/croviatrust-com/mcp/croviatrust-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/croviatrust-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/croviatrust-com/well-known/croviatrust-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/croviatrust-com-security.txt
- group: agent
  href: https://artifacts.apis.io/croviatrust-com/well-known/croviatrust-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/croviatrust-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/croviatrust-com/hosts/croviatrust-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/croviatrust-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/croviatrust-com/vendors/croviatrust-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/croviatrust-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/croviatrust-com/packages/croviatrust-com-packages.yml
  title: ''
  type: SDKs
  url: packages/croviatrust-com-packages.yml
- group: build
  href: https://artifacts.apis.io/croviatrust-com/packages/croviatrust-com-packages.yml
  title: ''
  type: Packages
  url: packages/croviatrust-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://croviatrust.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/croviatrust
- group: auth
  href: https://artifacts.apis.io/croviatrust-com/security/croviatrust-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/croviatrust-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/croviatrust-com/security/croviatrust-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/croviatrust-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://croviatrust.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/croviatrust/causari
- group: docs
  title: ''
  type: Documentation
  url: https://croviatrust.com/registry/tacet/
- group: docs
  title: ''
  type: APIReference
  url: https://croviatrust.com/registry/tacet/spec/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/croviatrust/countersign#public-data
created: '2026-11-04'
description: 'Crovia runs TACET: every hour, a public randomness beacon opens an epoch, Crovia fetches AI model cards, runs a published predicate, commits the results to a sparse Merkle map, signs the sheet and anchors it in Bitcoin. When a lab stays silent about training data, the silence becomes a proof anyone can verify offline. LACUNA certificates. EU AI Act Article 53 observatory. The platform provides transparent AI training-data disclosure through cryptographic verification.'
image: https://croviatrust.com/og-card.png?v=20260919
layout: provider
mcp_servers:
- description: Remote MCP server at croviatrust.com.
  name: Crovia MCP Server
  slug: croviatrust-com-mcp-yml
modified: '2026-12-23'
name: Crovia
nav: Providers
network: true
overview: 'Crovia is listed with 1 API on the [APIs.io](https://apis.io/) network: Trust Public API. Tagged areas include Artificial Intelligence, Transparency, Blockchain, Bitcoin, and Privacy.


  Crovia''s developer surface includes documentation, API reference, and 18 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 24.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 29.5
    discoverability: 86.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Crovia Domain Security
  slug: croviatrust-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Crovia Vulnerability Disclosure
  slug: croviatrust-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: croviatrust-com
tags:
- Artificial Intelligence
- Transparency
- Blockchain
- Bitcoin
- Privacy
website: https://croviatrust.com/
---
