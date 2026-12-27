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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: X-EGO Agentic Access
  operation_count: 10
  slug: x-ego-com-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.x-ego.com
  baseurl_source: declared
  description: The proof-of-human API from X-EGO — 2 operation(s) for proof-of-human.
  name: X-EGO Proof Of Human API
  slug: x-ego-com-proof-of-human-api
- baseURL: https://api.x-ego.com
  baseurl_source: declared
  description: The Verify Action API from X-EGO — 1 operation(s) for verify action.
  name: X-EGO Verify Action API
  slug: x-ego-com-verify-action-api
- baseURL: https://api.x-ego.com
  baseurl_source: declared
  description: The Verify Proof API from X-EGO — 1 operation(s) for verify proof.
  name: X-EGO Verify Proof API
  slug: x-ego-com-verify-proof-api
- baseURL: https://api.x-ego.com
  baseurl_source: declared
  description: The .well Known API from X-EGO — 1 operation(s) for .well known.
  name: X-EGO .well Known API
  slug: x-ego-com-well-known-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/x-ego-com/capabilities/x-ego-com-capability-edges.yml
  title: X-EGO Business Capability Map
  type: CapabilityMap
  url: capabilities/x-ego-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/x-ego-com/agentic-access/x-ego-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x-ego-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/x-ego-com/rules/x-ego-com-rules.yml
  title: ''
  type: Spectral
  url: rules/x-ego-com-rules.yml
- group: design
  href: https://artifacts.apis.io/x-ego-com/vocabulary/x-ego-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x-ego-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/x-ego-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/x-ego-com/errors/x-ego-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x-ego-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x-ego-com/conformance/x-ego-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x-ego-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x-ego-com/llms/x-ego-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x-ego-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/x-ego-com/mcp/x-ego-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/x-ego-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/x-ego-com/hosts/x-ego-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x-ego-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/x-ego-com/vendors/x-ego-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x-ego-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.x-ego.com
- group: auth
  href: https://artifacts.apis.io/x-ego-com/security/x-ego-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x-ego-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x-ego.com/
- group: docs
  title: ''
  type: Documentation
  url: https://x-ego.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://x-ego.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://x-ego.com/verify
created: '2026-11-28'
description: X-EGO provides a human‑verification protocol for AI agents, enabling a real person to approve specific actions via a cryptographic proof. Users obtain a Planetary ID for a small fee, then agents can request proof of approval through the X‑EGO API. The service emphasizes privacy, storing no personal data, and uses Ed25519 signatures and WebAuthn passkeys. It offers tools for generating proof URLs, verifying proofs, and verifying actions, with transparent pricing and open documentation.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.x-ego.com.
  name: X-EGO MCP Server
  slug: x-ego-com-mcp-yml
modified: '2026-11-28'
name: X-EGO
nav: Providers
network: true
overview: 'X-EGO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Proof Of Human API, Verify Action API, Verify Proof API, and 1 more. Tagged areas include Company, Human Verification, Artificial Intelligence, Privacy, and Cryptography.


  The X-EGO catalog on APIs.io includes 1 Spectral governance ruleset.


  X-EGO''s developer surface includes API reference, documentation, support, and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: X-EGO API Rules
  rule_count: 32
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 1
  slug: x-ego-com-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.71
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 48.0
    developer_ergonomics: 22.7
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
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
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: X-EGO Domain Security
  slug: x-ego-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: verify-proof
  slug: x-ego-com-verify-proof
  url: https://artifacts.apis.io/x-ego-com/skills/x-ego-com-verify-proof.md
slug: x-ego-com
tags:
- Company
- Human Verification
- Artificial Intelligence
- Privacy
- Cryptography
website: https://x-ego.com/
---
