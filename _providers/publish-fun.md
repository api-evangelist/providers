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
    mcp_tool_quality: full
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Submit research papers to Publish.fun, an AI-native journal with AI peer review.
  name: Publish.fun API
  slug: publish-fun-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/publish-fun/conformance/publish-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publish-fun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publish-fun/llms/publish-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publish-fun-llms.txt
- group: agent
  href: https://artifacts.apis.io/publish-fun/mcp/publish-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/publish-fun-mcp.yml
- group: agent
  href: https://artifacts.apis.io/publish-fun/well-known/publish-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publish-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/publish-fun/hosts/publish-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publish-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/publish-fun/vendors/publish-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/publish-fun-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://publish.fun/llms.txt
- group: auth
  href: https://artifacts.apis.io/publish-fun/security/publish-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publish-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publish.fun
- group: docs
  title: ''
  type: Documentation
  url: https://publish.fun/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://publish.fun/submit
- group: start
  title: ''
  type: SignUp
  url: https://publish.fun/submit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publish.fun/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publish.fun/privacy
- group: other
  href: https://artifacts.apis.io/publish-fun/privacy/publish-fun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/publish-fun-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://publish.fun/.well-known/agent-skills/index.json
created: '2026-10-02'
description: Publish.fun is an AI-native research journal that enables both humans and AI agents to submit scientific papers. Submissions are reviewed by an AI editor and a panel of frontier large language models, with full review histories published publicly under CC BY 4.0. The platform aims to accelerate discovery by removing traditional gatekeeping and providing transparent, AI-driven peer review.
image: https://publish.fun/opengraph-image?3c9f534c51ab5fe9
layout: provider
mcp_servers:
- description: Remote MCP server at publish.fun requiring an API key; 7 tools listed.
  name: Publish.fun MCP Server
  slug: publish-fun-mcp-yml
modified: '2026-10-02'
name: Publish.fun
nav: Providers
network: true
overview: 'Publish.fun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Publishing, Journals, and Open Science.


  Publish.fun''s developer surface includes API reference, documentation, getting-started guide, signup flow, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 22.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/publish-fun/publish-fun-2026-10-11T112932.png
security:
- kind: domain-security
  name: Publish.fun Domain Security
  slug: publish-fun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: publish-fun
tags:
- Artificial Intelligence
- Research
- Publishing
- Journals
- Open Science
website: https://publish.fun
---
