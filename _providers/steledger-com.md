---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Steledger Agentic Access
  operation_count: 22
  slug: steledger-com-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- description: ''
  name: Steledger API
  slug: steledger-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Addresses API from Steledger — 1 operation(s) for addresses.
  name: Steledger Addresses API
  slug: steledger-com-addresses-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Auth API from Steledger — 7 operation(s) for auth.
  name: Steledger Auth API
  slug: steledger-com-auth-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Feedback API from Steledger — 1 operation(s) for feedback.
  name: Steledger Feedback API
  slug: steledger-com-feedback-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Healthz API from Steledger — 1 operation(s) for healthz.
  name: Steledger Healthz API
  slug: steledger-com-healthz-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The History API from Steledger — 1 operation(s) for history.
  name: Steledger History API
  slug: steledger-com-history-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Info API from Steledger — 1 operation(s) for info.
  name: Steledger Info API
  slug: steledger-com-info-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Me API from Steledger — 1 operation(s) for me.
  name: Steledger Me API
  slug: steledger-com-me-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Nvs API from Steledger — 5 operation(s) for nvs.
  name: Steledger Nvs API
  slug: steledger-com-nvs-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Records API from Steledger — 1 operation(s) for records.
  name: Steledger Records API
  slug: steledger-com-records-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Stats API from Steledger — 1 operation(s) for stats.
  name: Steledger Stats API
  slug: steledger-com-stats-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Status API from Steledger — 1 operation(s) for status.
  name: Steledger Status API
  slug: steledger-com-status-api
- baseURL: https://api.steledger.com
  baseurl_source: declared
  description: The Steledger (edge) API from Steledger — 1 operation(s) for steledger (edge).
  name: Steledger Steledger (edge) API
  slug: steledger-com-steledger-edge-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/steledger-com/capabilities/steledger-com-capability-edges.yml
  title: Steledger Business Capability Map
  type: CapabilityMap
  url: capabilities/steledger-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/steledger-com/agentic-access/steledger-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steledger-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/steledger-com/rules/steledger-com-rules.yml
  title: ''
  type: Spectral
  url: rules/steledger-com-rules.yml
- group: design
  href: https://artifacts.apis.io/steledger-com/json-ld/steledger-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/steledger-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/steledger-com/vocabulary/steledger-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/steledger-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/steledger-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/steledger-com/data-model/steledger-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/steledger-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/steledger-com/security/steledger-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/steledger-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steledger-com/authentication/steledger-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steledger-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/steledger-com/errors/steledger-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/steledger-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/steledger-com/conformance/steledger-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steledger-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/steledger-com/llms/steledger-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steledger-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/steledger-com/mcp/steledger-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/steledger-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/steledger-com/well-known/steledger-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steledger-com-security.txt
- group: auth
  href: https://artifacts.apis.io/steledger-com/well-known/steledger-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steledger-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/steledger-com/well-known/steledger-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steledger-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/steledger-com/hosts/steledger-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steledger-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/steledger-com/vendors/steledger-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/steledger-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://steledger.com/privacy.md
- group: start
  title: ''
  type: Login
  url: https://api.steledger.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.steledger.com/docs/quickstart.md
- group: company
  title: ''
  type: Blog
  url: https://steledger.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://api.steledger.com/docs
- group: auth
  href: https://artifacts.apis.io/steledger-com/security/steledger-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/steledger-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steledger-com/security/steledger-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steledger-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steledger.com/
created: '2026-11-26'
description: Steledger provides a durable, blockchain‑backed record for AI agents to anchor their identity and memory. By leveraging Emercoin’s Name‑Value Storage, agents can claim an identity, write cryptographic hashes of decisions on‑chain, and later prove ownership without relying on any single company. The service offers open read endpoints and OAuth‑based write flows, enabling transparent auditability and long‑term persistence of AI‑generated data.
image: https://steledger.com/assets/og.png
jsonld:
- class_count: 16
  name: Steledger Com Context
  property_count: 37
  slug: steledger-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.steledger.com.
  name: Steledger MCP Server
  slug: steledger-com-mcp-yml
modified: '2026-11-26'
name: Steledger
nav: Providers
network: true
overview: 'Steledger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Addresses API, Auth API, Feedback API, and 10 more. Tagged areas include Artificial Intelligence, Identity, Blockchain, Memory, and Emercoin.


  The Steledger catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Steledger''s developer surface includes authentication, documentation, engineering blog, API reference, and 22 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Steledger API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: steledger-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 54.5
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Steledger Authentication
  slug: steledger-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Steledger Domain Security
  slug: steledger-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Steledger Vulnerability Disclosure
  slug: steledger-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: steledger-com-login-and-get-me
  slug: steledger-com-login-and-get-me
  url: https://artifacts.apis.io/steledger-com/skills/steledger-com-login-and-get-me.md
slug: steledger-com
tags:
- Artificial Intelligence
- Identity
- Blockchain
- Memory
- Emercoin
website: https://steledger.com/
---
