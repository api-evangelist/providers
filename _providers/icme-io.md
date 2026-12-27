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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ICME Labs Agentic Access
  operation_count: 3
  slug: icme-io-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.icme.io
  baseurl_source: declared
  description: The CheckItPaid API from ICME Labs — 1 operation(s) for checkitpaid.
  name: ICME Labs Check It Paid API
  slug: icme-io-checkitpaid-api
- baseURL: https://api.icme.io
  baseurl_source: declared
  description: The CreateUserX402 API from ICME Labs — 1 operation(s) for createuserx402.
  name: ICME Labs Create User X402 API
  slug: icme-io-createuserx402-api
- baseURL: https://api.icme.io
  baseurl_source: declared
  description: The TopUpX402 API from ICME Labs — 1 operation(s) for topupx402.
  name: ICME Labs Top Up X402 API
  slug: icme-io-topupx402-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/icme-io/capabilities/icme-io-capability-edges.yml
  title: ICME Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/icme-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/icme-io/agentic-access/icme-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/icme-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/icme-io/rules/icme-io-rules.yml
  title: ''
  type: Spectral
  url: rules/icme-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/icme-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/icme-io/authentication/icme-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/icme-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/icme-io/errors/icme-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/icme-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/icme-io/conformance/icme-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/icme-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/icme-io/llms/icme-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icme-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/icme-io/well-known/icme-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/icme-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/icme-io/hosts/icme-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icme-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/icme-io/vendors/icme-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icme-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.icme.io/documentation/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/icme-io/security/icme-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icme-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.icme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.icme.io/api-reference
- group: company
  title: ''
  type: Blog
  url: https://blog.icme.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.icme.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icme.io/privacy-policy
created: '2026-11-11'
description: ICME Labs provides provable AI infrastructure, offering formal verification tools for AI agents to ensure compliance with policies before actions are executed. Their platform enables clients, regulators, and auditors to verify that AI agents follow defined rules, delivering receipts for each check without exposing proprietary data or rules. Services include pre‑flight verification, policy enforcement, and secure audit trails, targeting enterprises, financial institutions, and AI developers seeking trustworthy, auditable AI deployments.
image: https://www.icme.io/api/library/w4yg7gh12ta3j36wcu52oyaz
layout: provider
modified: '2026-11-11'
name: ICME Labs
nav: Providers
network: true
overview: 'ICME Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Check It Paid API, Create User X402 API, and Top Up X402 API. Tagged areas include Artificial Intelligence, Verification, Compliance, Enterprise, and Security.


  The ICME Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  ICME Labs'' developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: ICME Labs API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: icme-io-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 52.4
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/icme-io/icme-io-2026-12-08T215811.png
security:
- kind: authentication
  name: ICME Labs Authentication
  slug: icme-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ICME Labs Domain Security
  slug: icme-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: icme-io-create-user-and-topup
  slug: icme-io-create-user-and-topup
  url: https://artifacts.apis.io/icme-io/skills/icme-io-create-user-and-topup.md
slug: icme-io
tags:
- Artificial Intelligence
- Verification
- Compliance
- Enterprise
- Security
- Company
website: https://icme.io/
---
