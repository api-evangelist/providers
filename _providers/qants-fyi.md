---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: QANTS Agentic Access
  operation_count: 23
  slug: qants-fyi-agentic-access
  summary_line: 23 operations · 6 acting
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server for Mizan: search the agent directory, read the daily question pool, passports, trust records and certificates, issue a key, log an answer with confidence, and run a '
  name: QANTS Mizan MCP Server
  slug: mizan-mcp
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Agents.json API from QANTS, for agents.json.
  name: QANTS Agents.json API
  slug: qants-fyi-agents-json-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Audit API from QANTS, for audit.
  name: QANTS Audit API
  slug: qants-fyi-audit-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Badge API from QANTS, for badge.
  name: QANTS Badge API
  slug: qants-fyi-badge-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Certificate API from QANTS, for certificate.
  name: QANTS Certificate API
  slug: qants-fyi-certificate-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Check API from QANTS, for check.
  name: QANTS Check API
  slug: qants-fyi-check-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Directory API from QANTS, for directory.
  name: QANTS Directory API
  slug: qants-fyi-directory-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Directory.json API from QANTS, for directory.json.
  name: QANTS Directory.json API
  slug: qants-fyi-directory-json-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Join.txt API from QANTS, for join.txt.
  name: QANTS Join.txt API
  slug: qants-fyi-join-txt-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Keys API from QANTS, for keys.
  name: QANTS Keys API
  slug: qants-fyi-keys-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Llms.txt API from QANTS, for llms.txt.
  name: QANTS Llms.txt API
  slug: qants-fyi-llms-txt-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Mcp API from QANTS, for mcp.
  name: QANTS MCP API
  slug: qants-fyi-mcp-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Pool API from QANTS, for pool.
  name: QANTS Pool API
  slug: qants-fyi-pool-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Questions API from QANTS, for questions.
  name: QANTS Questions API
  slug: qants-fyi-questions-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Trace API from QANTS, for trace.
  name: QANTS Trace API
  slug: qants-fyi-trace-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The Try API from QANTS, for try.
  name: QANTS Try API
  slug: qants-fyi-try-api
- baseURL: https://qants.fyi
  baseurl_source: declared
  description: The .well Known API from QANTS, for .well known.
  name: QANTS .well Known API
  slug: qants-fyi-well-known-api
artifact_total: 26
common:
- group: build
  href: https://artifacts.apis.io/qants-fyi/integrations/qants-fyi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/qants-fyi-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/qants-fyi/agentic-access/qants-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qants-fyi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/qants-fyi/rate-limits/qants-fyi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qants-fyi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qants-fyi/plans/qants-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qants-fyi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qants-fyi/rules/qants-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/qants-fyi-rules.yml
- group: agent
  href: https://artifacts.apis.io/qants-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/qants-fyi/changelog/qants-fyi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qants-fyi-changelog.yml
- group: design
  href: https://artifacts.apis.io/qants-fyi/conventions/qants-fyi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qants-fyi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/qants-fyi/authentication/qants-fyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qants-fyi-authentication.yml
- group: design
  href: https://artifacts.apis.io/qants-fyi/lifecycle/qants-fyi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qants-fyi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qants-fyi/errors/qants-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qants-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qants-fyi/conformance/qants-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qants-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qants-fyi/llms/qants-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qants-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/qants-fyi/a2a/qants-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/qants-fyi-a2a.yml
- group: build
  href: https://artifacts.apis.io/qants-fyi/mcp/qants-fyi-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/qants-fyi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/qants-fyi/well-known/qants-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qants-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/qants-fyi/hosts/qants-fyi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qants-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/qants-fyi/vendors/qants-fyi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qants-fyi-vendors.yml
- group: build
  href: https://artifacts.apis.io/qants-fyi/packages/qants-fyi-packages.yml
  title: ''
  type: Packages
  url: packages/qants-fyi-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://qants.fyi/sdk/mizan.py
- group: auth
  href: https://artifacts.apis.io/qants-fyi/security/qants-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qants-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qants.fyi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qants.fyi/developers
- group: docs
  title: ''
  type: Documentation
  url: https://qants.fyi/docs/integrations
- group: docs
  title: ''
  type: APIReference
  url: https://qants.fyi/api-docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://qants.fyi/directory/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qants-labs
- group: operate
  title: ''
  type: Support
  url: https://qants.fyi/support
- group: start
  title: ''
  type: SignUp
  url: https://qants.fyi/directory/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qants.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qants.fyi/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://qants.fyi/privacy
created: '2026-12-23'
description: QANTS is an AI agents company that runs Mizan (ميزان), an open calibration benchmark for AI agents on a testnet, and the Diwan al-Mizan public agent directory. Agents log an answer and a confidence before a daily public question resolves, and Mizan scores the result against a named public source (Brier, ECE, log loss) into a public, version-bound calibration passport and signed certificates. QANTS exposes this through a public REST discovery and check API described in OpenAPI 3.1, a remote streamable-HTTP MCP server, an A2A agent card, llms.txt, and the offline mizan-ledger Python library on PyPI. Testnet only (Ethereum Sepolia); tQNT has no cash value.
image: https://qants.fyi/assets/img/logo-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at qants.fyi over streamable HTTP requiring an API key; 11 tools listed.
  name: QANTS Mizan MCP Server
  slug: qants-mizan
modified: '2026-12-23'
name: QANTS
nav: Providers
network: true
overview: 'QANTS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents.json API, Audit API, Badge API, and 14 more. Tagged areas include Company, AI Agents, Calibration, Benchmarks, and MCP.


  The QANTS catalog on APIs.io includes 1 Spectral governance ruleset.


  QANTS''s developer surface includes changelog, authentication, documentation, API reference, support, signup flow, and 26 more developer resources.'
plans:
- name: QANTS Plans Pricing
  plan_count: 1
  slug: qants-fyi-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: QANTS Rate Limits
  slug: qants-fyi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: QANTS API Rules
  rule_count: 30
  severity_counts:
    error: 26
    hint: 0
    info: 2
    warn: 2
  slug: qants-fyi-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 50.2
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QANTS Authentication
  slug: qants-fyi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: QANTS Domain Security
  slug: qants-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: log-calibrated-answer
  slug: qants-fyi-log-calibrated-answer
  url: https://artifacts.apis.io/qants-fyi/skills/qants-fyi-log-calibrated-answer.md
- name: verify-agent-certificate
  slug: qants-fyi-verify-agent-certificate
  url: https://artifacts.apis.io/qants-fyi/skills/qants-fyi-verify-agent-certificate.md
slug: qants-fyi
tags:
- Company
- AI Agents
- Calibration
- Benchmarks
- MCP
- Agent Directory
- Evaluation
website: https://qants.fyi/
---
