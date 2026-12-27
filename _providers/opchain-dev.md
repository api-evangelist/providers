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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First‑party API design and build harness offering OpenAPI/GraphQL authoring, versioning, SDK generation, and conformance testing.
  name: Opchain API
  slug: opchain-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/opchain-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://opchain.dev/security/
- group: design
  href: https://artifacts.apis.io/opchain-dev/conformance/opchain-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opchain-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opchain-dev/llms/opchain-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opchain-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/opchain-dev/mcp/opchain-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opchain-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/opchain-dev/well-known/opchain-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opchain-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/opchain-dev/well-known/opchain-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opchain-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/opchain-dev/hosts/opchain-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opchain-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/opchain-dev/vendors/opchain-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opchain-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://opchain.dev/status
- group: auth
  title: ''
  type: Security
  url: https://opchain.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opchain.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://opchain.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://opchain.dev/blog
- group: auth
  href: https://artifacts.apis.io/opchain-dev/security/opchain-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opchain-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opchain-dev/security/opchain-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opchain-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opchain-dev/security/opchain-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opchain-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opchain.dev/
created: '2026-11-19'
description: Opchain is an open-source platform offering a suite of AI‑enhanced development skills that automate the full software lifecycle—from discovery and design through build, audit, deployment, and ongoing operations. It provides a skill‑chain architecture, a checkpoint protocol for state persistence, and integrations with large language models like Claude and Codex, enabling teams to accelerate product delivery while maintaining compliance and observability.
image: https://opchain.dev/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at opchain.dev.
  name: Opchain MCP Server
  slug: opchain-dev-mcp-yml
modified: '2026-11-19'
name: Opchain
nav: Providers
network: true
overview: 'Opchain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Development Tools, Automation, and Platform.


  Opchain''s developer surface includes changelog, engineering blog, and 16 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 20.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 76.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opchain Domain Security
  slug: opchain-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opchain Vulnerability Disclosure
  slug: opchain-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Opchain Trust Center
  slug: opchain-dev-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: opchain-dev
tags:
- Artificial Intelligence
- Open Source
- Development Tools
- Automation
- Platform
website: https://opchain.dev/
---
