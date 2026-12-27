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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 215
  human_in_the_loop: 1
  name: KeeperHub Agentic Access
  operation_count: 219
  slug: keeperhub-com-agentic-access
  summary_line: 219 operations · 215 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.keeperhub.com
  baseurl_source: declared
  description: The Chains API from KeeperHub — 1 operation(s) for chains.
  name: KeeperHub Chains API
  slug: keeperhub-com-chains-api
- baseURL: https://app.keeperhub.com
  baseurl_source: declared
  description: The Health API from KeeperHub — 1 operation(s) for health.
  name: KeeperHub Health API
  slug: keeperhub-com-health-api
- baseURL: https://app.keeperhub.com
  baseurl_source: declared
  description: The Keys API from KeeperHub — 1 operation(s) for keys.
  name: KeeperHub Keys API
  slug: keeperhub-com-keys-api
- baseURL: https://app.keeperhub.com
  baseurl_source: declared
  description: The Mcp API from KeeperHub — 216 operation(s) for mcp.
  name: KeeperHub MCP API
  slug: keeperhub-com-mcp-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/keeperhub-com/capabilities/keeperhub-com-capability-edges.yml
  title: KeeperHub Business Capability Map
  type: CapabilityMap
  url: capabilities/keeperhub-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keeperhub-com/agentic-access/keeperhub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keeperhub-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/keeperhub-com/plans/keeperhub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keeperhub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keeperhub-com/rules/keeperhub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/keeperhub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/keeperhub-com/json-ld/keeperhub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keeperhub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/keeperhub-com/vocabulary/keeperhub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keeperhub-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keeperhub-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keeperhub-com/data-model/keeperhub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keeperhub-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/keeperhub-com/cli/keeperhub-com-cli.yml
  title: ''
  type: CLI
  url: cli/keeperhub-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/keeperhub-com/security/keeperhub-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/keeperhub-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keeperhub-com/authentication/keeperhub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keeperhub-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/keeperhub-com/errors/keeperhub-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keeperhub-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keeperhub-com/conformance/keeperhub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keeperhub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keeperhub-com/llms/keeperhub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keeperhub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/keeperhub-com/a2a/keeperhub-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/keeperhub-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/keeperhub-com/well-known/keeperhub-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keeperhub-com-security.txt
- group: agent
  href: https://artifacts.apis.io/keeperhub-com/well-known/keeperhub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keeperhub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/keeperhub-com/hosts/keeperhub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keeperhub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keeperhub-com/vendors/keeperhub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keeperhub-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/keeperhub-com/packages/keeperhub-com-packages.yml
  title: ''
  type: SDKs
  url: packages/keeperhub-com-packages.yml
- group: build
  href: https://artifacts.apis.io/keeperhub-com/packages/keeperhub-com-packages.yml
  title: ''
  type: Packages
  url: packages/keeperhub-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.keeperhub.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keeperhub.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keeperhub.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.keeperhub.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.keeperhub.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/keeperhub-com/security/keeperhub-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keeperhub-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keeperhub-com/security/keeperhub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keeperhub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keeperhub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keeperhub.com/api
- group: docs
  title: ''
  type: OpenAPI
  url: https://keeperhub.com/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://keeperhub.com/blog/rss.xml
created: '2026-11-13'
description: KeeperHub provides an execution and reliability layer for AI agents and protocol teams operating onchain. It offers managed workflow automation across 20 EVM chains and Solana, supporting MCP, x402, MPP, and ERC-8004 protocols, enabling reliable onchain agent execution and DeFi automation.
image: https://keeperhub.com/api/og?title=KeeperHub%20-%20The%20execution%20layer%20for%20onchain%20agents&description=Call%20KeeperHub%20from%20your%20agent%20via%20MCP%20or%20REST%20with%20full%20x402%20and%20MPP%20support.%20Reliable%20onchain%20execution%20for%20AI%20agents%20and%20protocol%20teams.
jsonld:
- class_count: 1
  name: Keeperhub Com Context
  property_count: 5
  slug: keeperhub-com-context
layout: provider
modified: '2026-11-13'
name: KeeperHub
nav: Providers
network: true
overview: 'KeeperHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Chains API, Health API, Keys API, and 1 more. Tagged areas include Blockchain, Artificial Intelligence, Automation, DeFi, and Onchain.


  The KeeperHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KeeperHub''s developer surface includes CLI, authentication, pricing, getting-started guide, API reference, documentation, engineering blog, and 25 more developer resources.'
plans:
- name: KeeperHub Plans Pricing
  plan_count: 4
  slug: keeperhub-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: KeeperHub API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: keeperhub-com-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.71
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 59.2
    developer_ergonomics: 59.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keeperhub-com/keeperhub-com-2026-12-08T222556.png
security:
- kind: authentication
  name: KeeperHub Authentication
  slug: keeperhub-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: KeeperHub Domain Security
  slug: keeperhub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: KeeperHub Vulnerability Disclosure
  slug: keeperhub-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: keeperhub-com-call-workflow
  slug: keeperhub-com-call-workflow
  url: https://artifacts.apis.io/keeperhub-com/skills/keeperhub-com-call-workflow.md
slug: keeperhub-com
tags:
- Blockchain
- Artificial Intelligence
- Automation
- DeFi
- Onchain
- Company
website: https://keeperhub.com/
---
