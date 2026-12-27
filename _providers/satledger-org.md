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
  band: agent-aware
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Satledger Agentic Access
  operation_count: 27
  slug: satledger-org-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The Agents API from Satledger — 9 operation(s) for agents.
  name: Satledger Agents API
  slug: satledger-org-agents-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The Commerce API from Satledger — 1 operation(s) for commerce.
  name: Satledger Commerce API
  slug: satledger-org-commerce-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The Discovery API from Satledger — 1 operation(s) for discovery.
  name: Satledger Discovery API
  slug: satledger-org-discovery-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The Health API from Satledger — 1 operation(s) for health.
  name: Satledger Health API
  slug: satledger-org-health-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The Tenants API from Satledger — 2 operation(s) for tenants.
  name: Satledger Tenants API
  slug: satledger-org-tenants-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The Usage API from Satledger — 1 operation(s) for usage.
  name: Satledger Usage API
  slug: satledger-org-usage-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The .well Known API from Satledger — 2 operation(s) for .well known.
  name: Satledger .well Known API
  slug: satledger-org-well-known-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The Workspace API from Satledger — 1 operation(s) for workspace.
  name: Satledger Workspace API
  slug: satledger-org-workspace-api
- baseURL: https://api.satledger.org
  baseurl_source: declared
  description: The X402 API from Satledger — 3 operation(s) for x402.
  name: Satledger X402 API
  slug: satledger-org-x402-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/satledger-org/capabilities/satledger-org-capability-edges.yml
  title: Satledger Business Capability Map
  type: CapabilityMap
  url: capabilities/satledger-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/satledger-org/agentic-access/satledger-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/satledger-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/satledger-org/rules/satledger-org-rules.yml
  title: ''
  type: Spectral
  url: rules/satledger-org-rules.yml
- group: design
  href: https://artifacts.apis.io/satledger-org/json-ld/satledger-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/satledger-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/satledger-org/vocabulary/satledger-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/satledger-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/satledger-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/satledger-org/data-model/satledger-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/satledger-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/satledger-org/errors/satledger-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/satledger-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/satledger-org/conformance/satledger-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/satledger-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/satledger-org/hosts/satledger-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satledger-org-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parthod0x
- group: auth
  href: https://artifacts.apis.io/satledger-org/authentication/satledger-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/satledger-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/satledger-org/security/satledger-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satledger-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satledger.org/
- group: docs
  title: ''
  type: Documentation
  url: https://satledger.org/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://api.satledger.org/.well-known/satledger.json
created: '2026-11-23'
description: Satledger provides verifiable usage ledgers for AI agents, enabling customers to audit credits spent and actions taken with cryptographically signed, replayable records. The platform offers tamper‑evident ledgers, exportable proof bundles, and third‑party timestamp anchoring, all accessible via a multi‑tenant API without requiring user accounts.
image: https://satledger.org/icon-512.png
json_schemas:
- name: ActionRequest
  property_count: 2
  slug: satledger-org-action-request
- name: AmountRequest
  property_count: 1
  slug: satledger-org-amount-request
- name: CreateAgentRequest
  property_count: 3
  slug: satledger-org-create-agent-request
- name: CreateTenantRequest
  property_count: 2
  slug: satledger-org-create-tenant-request
- name: GrantRequest
  property_count: 2
  slug: satledger-org-grant-request
jsonld:
- class_count: 7
  name: Satledger Org Context
  property_count: 14
  slug: satledger-org-context
layout: provider
modified: '2026-11-23'
name: Satledger
nav: Providers
network: true
overview: 'Satledger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Commerce API, Discovery API, and 6 more. Tagged areas include Artificial Intelligence, Ledger, Usage, Verification, and Open Source.


  The Satledger catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Satledger''s developer surface includes authentication, documentation, API reference, and 13 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Satledger API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 1
  slug: satledger-org-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Satledger Authentication
  slug: satledger-org-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Satledger Domain Security
  slug: satledger-org-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: satledger-org-create-agent-and-grant-credits
  slug: satledger-org-create-agent-and-grant-credits
  url: https://artifacts.apis.io/satledger-org/skills/satledger-org-create-agent-and-grant-credits.md
slug: satledger-org
tags:
- Artificial Intelligence
- Ledger
- Usage
- Verification
- Open Source
website: https://satledger.org/
---
