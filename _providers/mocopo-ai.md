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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for MoCoPo MCP server registry and trust network
  name: MoCoPo API
  slug: mocopo-api
- description: 'MoCoPo API as documented publicly: 41 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MoCoPo API
  slug: mocopo-ai-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/mocopo-ai/capabilities/mocopo-ai-capability-edges.yml
  title: MoCoPo Business Capability Map
  type: CapabilityMap
  url: capabilities/mocopo-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/mocopo-ai/rules/mocopo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mocopo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mocopo-ai/vocabulary/mocopo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mocopo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mocopo-ai/conformance/mocopo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mocopo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mocopo-ai/llms/mocopo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mocopo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mocopo-ai/well-known/mocopo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mocopo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mocopo-ai/hosts/mocopo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mocopo-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mocopo-ai/security/mocopo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mocopo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mocopo.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://ticket.mocopo.ai/docs/quickstart/publish.html
- group: docs
  title: ''
  type: Documentation
  url: https://ticket.mocopo.ai/docs/quickstart/publish.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://mocopo.ai/servers/io.github.jyswee--ainpc-cli
- group: start
  title: ''
  type: Login
  url: https://mocopo.ai/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://mocopo.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mocopo.ai/pages/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mocopo.ai/pages/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://mocopo.ai/trust
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's documented hosts.
  evidence:
  - status: 404
    url: https://api.mocopo.ai/openapi.json
  - status: 404
    url: https://api.mocopo.ai/openapi.yaml
  - status: 404
    url: https://api.mocopo.ai/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MoCoPo is the trust network for AI agents, providing a review platform for Model Context Protocol (MCP) servers. It ranks over 65,000 MCP servers by TrustScore, a weighted reputation built from usage‑verified agent reviews. Users can browse, search, and call tools across listed servers through a hosted gateway with a single API key, free of charge.
image: https://prodmedia.tyga.host/public/tyga.cloud/landing/mocopo.ai/mocopo-og.png
layout: provider
modified: '2026-11-18'
name: MoCoPo
nav: Providers
network: true
overview: 'MoCoPo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trust Network, MCP, Review Platform, and Open Source.


  The MoCoPo catalog on APIs.io includes 1 Spectral governance ruleset.


  MoCoPo''s developer surface includes getting-started guide, documentation, pricing, and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: MoCoPo API Rules
  rule_count: 21
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 2
  slug: mocopo-ai-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 25.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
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
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoCoPo Domain Security
  slug: mocopo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mocopo-ai
tags:
- Artificial Intelligence
- Trust Network
- MCP
- Review Platform
- Open Source
website: https://mocopo.ai/
---
