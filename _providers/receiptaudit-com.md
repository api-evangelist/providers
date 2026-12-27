---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Receipt Audit Agentic Access
  operation_count: 5
  slug: receiptaudit-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://receiptaudit.com
  baseurl_source: declared
  description: The Account API from Receipt Audit — 2 operation(s) for account.
  name: Receipt Audit Account API
  slug: receiptaudit-com-account-api
- baseURL: https://receiptaudit.com
  baseurl_source: declared
  description: The Feedback API from Receipt Audit — 1 operation(s) for feedback.
  name: Receipt Audit Feedback API
  slug: receiptaudit-com-feedback-api
- baseURL: https://receiptaudit.com
  baseurl_source: declared
  description: The Keys API from Receipt Audit — 1 operation(s) for keys.
  name: Receipt Audit Keys API
  slug: receiptaudit-com-keys-api
- baseURL: https://receiptaudit.com
  baseurl_source: declared
  description: The Receipts API from Receipt Audit — 1 operation(s) for receipts.
  name: Receipt Audit Receipts API
  slug: receiptaudit-com-receipts-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/receiptaudit-com/capabilities/receiptaudit-com-capability-edges.yml
  title: Receipt Audit Business Capability Map
  type: CapabilityMap
  url: capabilities/receiptaudit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/receiptaudit-com/agentic-access/receiptaudit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/receiptaudit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/receiptaudit-com/plans/receiptaudit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/receiptaudit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/receiptaudit-com/rules/receiptaudit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/receiptaudit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/receiptaudit-com/json-ld/receiptaudit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/receiptaudit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/receiptaudit-com/vocabulary/receiptaudit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/receiptaudit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/receiptaudit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/receiptaudit-com/data-model/receiptaudit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/receiptaudit-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/receiptaudit-com/security/receiptaudit-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/receiptaudit-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/receiptaudit-com/errors/receiptaudit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/receiptaudit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/receiptaudit-com/conformance/receiptaudit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/receiptaudit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/receiptaudit-com/llms/receiptaudit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/receiptaudit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/receiptaudit-com/mcp/receiptaudit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/receiptaudit-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/receiptaudit-com/well-known/receiptaudit-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/receiptaudit-com-security.txt
- group: agent
  href: https://artifacts.apis.io/receiptaudit-com/well-known/receiptaudit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/receiptaudit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/receiptaudit-com/hosts/receiptaudit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/receiptaudit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/receiptaudit-com/vendors/receiptaudit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/receiptaudit-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/receiptaudit-com/authentication/receiptaudit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/receiptaudit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/receiptaudit-com/security/receiptaudit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/receiptaudit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/receiptaudit-com/security/receiptaudit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/receiptaudit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://receiptaudit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://receiptaudit.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://receiptaudit.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://receiptaudit.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://receiptaudit.com/terms
created: '2026-11-22'
description: Receipt Audit provides a free fake receipt checker that detects AI‑generated, edited, and duplicate receipts. It offers a REST API and MCP server for developers and AI agents to programmatically verify receipt authenticity, with no account required for up to five daily checks. The service stores only fingerprint hashes and does not retain full receipt images, ensuring privacy while enabling fraud detection across users.
image: https://receiptaudit.com/opengraph-image
jsonld:
- class_count: 6
  name: Receiptaudit Com Context
  property_count: 11
  slug: receiptaudit-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at receiptaudit.com.
  name: Receipt Audit MCP Server
  slug: receiptaudit-com-mcp-yml
modified: '2026-11-22'
name: Receipt Audit
nav: Providers
network: true
overview: 'Receipt Audit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Feedback API, Keys API, and 1 more. Tagged areas include Company, Artificial Intelligence, Fraud Prevention, Receipts, and OpenAPI.


  The Receipt Audit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Receipt Audit''s developer surface includes authentication, pricing, and 23 more developer resources.'
plans:
- name: Receipt Audit Plans Pricing
  plan_count: 5
  slug: receiptaudit-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Receipt Audit API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: receiptaudit-com-rules
score:
  band: developing
  composite: 45.2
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
    base: 43.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
  name: Receipt Audit Authentication
  slug: receiptaudit-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Receipt Audit Domain Security
  slug: receiptaudit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Receipt Audit Vulnerability Disclosure
  slug: receiptaudit-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: receipt-audit
  slug: receiptaudit-com-receipt-audit
  url: https://artifacts.apis.io/receiptaudit-com/skills/receiptaudit-com-receipt-audit.md
slug: receiptaudit-com
tags:
- Company
- Artificial Intelligence
- Fraud Prevention
- Receipts
- OpenAPI
website: https://receiptaudit.com/
---
