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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Is It Trust-Ready Agentic Access
  operation_count: 7
  slug: isittrustready-ai-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.isittrustready.ai
  baseurl_source: declared
  description: The Badge API from Is It Trust-Ready — 1 operation(s) for badge.
  name: Is It Trust-Ready Badge API
  slug: isittrustready-ai-badge-api
- baseURL: https://api.isittrustready.ai
  baseurl_source: declared
  description: The Jwk API from Is It Trust-Ready — 1 operation(s) for jwk.
  name: Is It Trust-Ready Jwk API
  slug: isittrustready-ai-jwk-api
- baseURL: https://api.isittrustready.ai
  baseurl_source: declared
  description: The Mcp API from Is It Trust-Ready — 1 operation(s) for mcp.
  name: Is It Trust-Ready MCP API
  slug: isittrustready-ai-mcp-api
- baseURL: https://api.isittrustready.ai
  baseurl_source: declared
  description: The Og API from Is It Trust-Ready — 1 operation(s) for og.
  name: Is It Trust-Ready Og API
  slug: isittrustready-ai-og-api
- baseURL: https://api.isittrustready.ai
  baseurl_source: declared
  description: The R API from Is It Trust-Ready — 1 operation(s) for r.
  name: Is It Trust-Ready R API
  slug: isittrustready-ai-r-api
- baseURL: https://api.isittrustready.ai
  baseurl_source: declared
  description: The Rubric.json API from Is It Trust-Ready — 1 operation(s) for rubric.json.
  name: Is It Trust-Ready Rubric.json API
  slug: isittrustready-ai-rubric-json-api
- baseURL: https://api.isittrustready.ai
  baseurl_source: declared
  description: The Scan API from Is It Trust-Ready — 1 operation(s) for scan.
  name: Is It Trust-Ready Scan API
  slug: isittrustready-ai-scan-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/isittrustready-ai/capabilities/isittrustready-ai-capability-edges.yml
  title: Is It Trust-Ready Business Capability Map
  type: CapabilityMap
  url: capabilities/isittrustready-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/isittrustready-ai/agentic-access/isittrustready-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/isittrustready-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/isittrustready-ai/rules/isittrustready-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/isittrustready-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/isittrustready-ai/json-ld/isittrustready-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isittrustready-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/isittrustready-ai/vocabulary/isittrustready-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isittrustready-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/isittrustready-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/isittrustready-ai/data-model/isittrustready-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isittrustready-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/isittrustready-ai/security/isittrustready-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/isittrustready-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/isittrustready-ai/errors/isittrustready-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/isittrustready-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/isittrustready-ai/conformance/isittrustready-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isittrustready-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/isittrustready-ai/llms/isittrustready-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isittrustready-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/isittrustready-ai/a2a/isittrustready-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/isittrustready-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/isittrustready-ai/well-known/isittrustready-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/isittrustready-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/isittrustready-ai/well-known/isittrustready-ai-isittrustready-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/isittrustready-ai-isittrustready-security.txt
- group: agent
  href: https://artifacts.apis.io/isittrustready-ai/well-known/isittrustready-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isittrustready-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/isittrustready-ai/hosts/isittrustready-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isittrustready-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/isittrustready-ai/vendors/isittrustready-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isittrustready-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/isittrustready-ai/security/isittrustready-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isittrustready-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isittrustready-ai/security/isittrustready-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isittrustready-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isittrustready.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://isittrustready.ai/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Is It Trust-Ready provides a web service that scans any domain for agent‑trust readiness, offering verifiable TrustScores that attest to identity, alignment, accountability and security. Users can submit a domain to receive a signed score and badge, while the platform also offers its own self‑assessment report and integrates with the Mnemom trust ecosystem.
image: https://www.isittrustready.ai/og.png
json_schemas:
- name: ScanRequest
  property_count: 1
  slug: isittrustready-ai-scan-request
- name: ScanResult
  property_count: 8
  slug: isittrustready-ai-scan-result
jsonld:
- class_count: 2
  name: Isittrustready Ai Context
  property_count: 8
  slug: isittrustready-ai-context
layout: provider
modified: '2026-11-12'
name: Is It Trust-Ready
nav: Providers
network: true
overview: 'Is It Trust-Ready publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Badge API, Jwk API, MCP API, and 4 more. Tagged areas include Trust Score, Agentic Web, and AI Agents.


  The Is It Trust-Ready catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Is It Trust-Ready API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: isittrustready-ai-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 1.7
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/isittrustready-ai/isittrustready-ai-2026-12-08T221346.png
security:
- kind: domain-security
  name: Is It Trust-Ready Domain Security
  slug: isittrustready-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Is It Trust-Ready Vulnerability Disclosure
  slug: isittrustready-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: isittrustready-ai-scan-and-get-result
  slug: isittrustready-ai-scan-and-get-result
  url: https://artifacts.apis.io/isittrustready-ai/skills/isittrustready-ai-scan-and-get-result.md
slug: isittrustready-ai
tags:
- Trust Score
- Agentic Web
- AI Agents
website: https://isittrustready.ai/
---
