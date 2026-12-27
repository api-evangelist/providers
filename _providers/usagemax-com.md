---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: UsageMax Agentic Access
  operation_count: 32
  slug: usagemax-com-agentic-access
  summary_line: 32 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://usagemax.com
  baseurl_source: declared
  description: The Agent protocols API from UsageMax — 1 operation(s) for agent protocols.
  name: UsageMax Agent protocols API
  slug: usagemax-com-agent-protocols-api
- baseURL: https://usagemax.com
  baseurl_source: declared
  description: The CLI ingestion API from UsageMax — 8 operation(s) for cli ingestion.
  name: UsageMax CLI ingestion API
  slug: usagemax-com-cli-ingestion-api
- baseURL: https://usagemax.com
  baseurl_source: declared
  description: The Delegated OAuth API from UsageMax — 2 operation(s) for delegated oauth.
  name: UsageMax Delegated OAuth API
  slug: usagemax-com-delegated-oauth-api
- baseURL: https://usagemax.com
  baseurl_source: declared
  description: The Private gateway API from UsageMax — 5 operation(s) for private gateway.
  name: UsageMax Private gateway API
  slug: usagemax-com-private-gateway-api
- baseURL: https://usagemax.com
  baseurl_source: declared
  description: The Public reads API from UsageMax — 13 operation(s) for public reads.
  name: UsageMax Public reads API
  slug: usagemax-com-public-reads-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/usagemax-com/capabilities/usagemax-com-capability-edges.yml
  title: UsageMax Business Capability Map
  type: CapabilityMap
  url: capabilities/usagemax-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usagemax-com/agentic-access/usagemax-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usagemax-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usagemax-com/plans/usagemax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usagemax-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/rules/usagemax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usagemax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/json-ld/usagemax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usagemax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usagemax-com/vocabulary/usagemax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usagemax-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usagemax-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/data-model/usagemax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usagemax-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/usagemax-com/cli/usagemax-com-cli.yml
  title: ''
  type: CLI
  url: cli/usagemax-com-cli.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/conventions/usagemax-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usagemax-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/conventions/usagemax-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usagemax-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/usagemax-com/authentication/usagemax-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usagemax-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/usagemax-com/lifecycle/usagemax-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/usagemax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/lifecycle/usagemax-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usagemax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/errors/usagemax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usagemax-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usagemax-com/conformance/usagemax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usagemax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usagemax-com/llms/usagemax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usagemax-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usagemax-com/a2a/usagemax-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/usagemax-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/usagemax-com/mcp/usagemax-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usagemax-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usagemax-com/well-known/usagemax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usagemax-com-security.txt
- group: agent
  href: https://artifacts.apis.io/usagemax-com/well-known/usagemax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usagemax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usagemax-com/hosts/usagemax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usagemax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usagemax-com/vendors/usagemax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usagemax-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/usagemax-com/packages/usagemax-com-packages.yml
  title: ''
  type: SDKs
  url: packages/usagemax-com-packages.yml
- group: build
  href: https://artifacts.apis.io/usagemax-com/packages/usagemax-com-packages.yml
  title: ''
  type: Packages
  url: packages/usagemax-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/usagemax-com/security/usagemax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usagemax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usagemax-com/security/usagemax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usagemax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usagemax.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usagemax.com/developers/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usagemax.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usagemax.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://usagemax.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usagemax.com/privacy
- group: start
  title: ''
  type: Sandbox
  url: https://usagemax.com/sandbox
- group: auth
  title: ''
  type: Security
  url: https://usagemax.com/security
- group: start
  title: ''
  type: SignUp
  url: https://usagemax.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usagemax.com/terms
created: '2026-11-27'
description: UsageMax provides a platform for tracking and optimizing software usage across teams and organizations. It offers detailed analytics, automated reporting, and integration with popular development tools to help businesses understand how their applications are utilized, reduce waste, and improve licensing decisions. The service includes a sandbox environment for testing, comprehensive documentation, and support resources for developers.
image: https://usagemax.com/brand/social-card.png
json_schemas:
- name: CollectorStatus
  property_count: 19
  slug: usagemax-com-collector-status
- name: GatewayEvalRun
  property_count: 3
  slug: usagemax-com-gateway-eval-run
- name: GatewayOperations
  property_count: 15
  slug: usagemax-com-gateway-operations
- name: GatewayReceipt
  property_count: 18
  slug: usagemax-com-gateway-receipt
- name: NativeTelemetryBatch
  property_count: 1
  slug: usagemax-com-native-telemetry-batch
- name: SnapshotOperation
  property_count: 13
  slug: usagemax-com-snapshot-operation
jsonld:
- class_count: 26
  name: Usagemax Com Context
  property_count: 154
  slug: usagemax-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at usagemax.com.
  name: UsageMax MCP Server
  slug: usagemax-com-mcp-yml
modified: '2026-11-27'
name: UsageMax
nav: Providers
network: true
overview: 'UsageMax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent protocols API, CLI ingestion API, Delegated OAuth API, and 2 more. Tagged areas include Company, Software-as-a-Service, Analytics, Software Usage, and DevOps.


  The UsageMax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UsageMax''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, sandbox, signup flow, and 30 more developer resources.'
plans:
- name: UsageMax Plans Pricing
  plan_count: 4
  slug: usagemax-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: UsageMax API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: usagemax-com-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UsageMax Authentication
  slug: usagemax-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UsageMax Domain Security
  slug: usagemax-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: UsageMax Vulnerability Disclosure
  slug: usagemax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: usagemax-com-cli-ingestion
  slug: usagemax-com-cli-ingestion
  url: https://artifacts.apis.io/usagemax-com/skills/usagemax-com-cli-ingestion.md
- name: usagemax-com-get-public-profile
  slug: usagemax-com-get-public-profile
  url: https://artifacts.apis.io/usagemax-com/skills/usagemax-com-get-public-profile.md
slug: usagemax-com
tags:
- Company
- Software-as-a-Service
- Analytics
- Software Usage
- DevOps
website: https://usagemax.com/
---
