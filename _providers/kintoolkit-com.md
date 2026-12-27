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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: KinToolkit Agentic Access
  operation_count: 2
  slug: kintoolkit-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://kintoolkit.com
  baseurl_source: declared
  description: Public reference and integration discovery
  name: KinToolkit Discovery API
  slug: kintoolkit-com-discovery-api
- baseURL: https://kintoolkit.com
  baseurl_source: declared
  description: Stateless Streamable HTTP JSON-RPC label lookup
  name: KinToolkit MCP API
  slug: kintoolkit-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/kintoolkit-com/capabilities/kintoolkit-com-capability-edges.yml
  title: KinToolkit Business Capability Map
  type: CapabilityMap
  url: capabilities/kintoolkit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kintoolkit-com/agentic-access/kintoolkit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kintoolkit-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kintoolkit-com/rules/kintoolkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kintoolkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kintoolkit-com/json-ld/kintoolkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kintoolkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kintoolkit-com/vocabulary/kintoolkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kintoolkit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kintoolkit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kintoolkit-com/data-model/kintoolkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kintoolkit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kintoolkit-com/errors/kintoolkit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kintoolkit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kintoolkit-com/conformance/kintoolkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kintoolkit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kintoolkit-com/llms/kintoolkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kintoolkit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kintoolkit-com/mcp/kintoolkit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kintoolkit-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kintoolkit-com/well-known/kintoolkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kintoolkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kintoolkit-com/hosts/kintoolkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kintoolkit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kintoolkit-com/vendors/kintoolkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kintoolkit-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/kintoolkit-com/packages/kintoolkit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/kintoolkit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/kintoolkit-com/packages/kintoolkit-com-packages.yml
  title: ''
  type: Packages
  url: packages/kintoolkit-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kintoolkit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kintoolkit.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://kintoolkit.com/developers
- group: auth
  href: https://artifacts.apis.io/kintoolkit-com/security/kintoolkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kintoolkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kintoolkit.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kintoolkit.com/.well-known/agent-skills/index.json
created: '2026-11-13'
description: KinToolkit provides free, educational dosage calculators for children’s and infant medicines such as Tylenol, Motrin, and Zyrtec. The site offers interactive tools that let parents select a medicine and match the concentration on their bottle to obtain dosing guidance. It includes reference tables, label guides, and links to official drug information sources. The calculators are intended for educational purposes only and users are advised to verify concentrations and consult healthcare professionals before administering any medication.
image: https://kintoolkit.com/bottles/tylenol-bottle-display-800.webp
json_schemas:
- name: Catalog
  property_count: 10
  slug: kintoolkit-com-catalog
- name: JsonRpcResponse
  property_count: 0
  slug: kintoolkit-com-json-rpc-response
- name: McpMessage
  property_count: 0
  slug: kintoolkit-com-mcp-message
jsonld:
- class_count: 19
  name: Kintoolkit Com Context
  property_count: 43
  slug: kintoolkit-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at kintoolkit.com.
  name: KinToolkit MCP Server
  slug: kintoolkit-com-mcp-yml
modified: '2026-11-13'
name: KinToolkit
nav: Providers
network: true
overview: 'KinToolkit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and MCP API. Tagged areas include Healthcare, Dosage Calculator, Pediatrics, and Medication.


  The KinToolkit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KinToolkit''s developer surface includes API reference and 21 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: KinToolkit API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: kintoolkit-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.71
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 20.2
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kintoolkit-com/kintoolkit-com-2026-12-08T222838.png
security:
- kind: domain-security
  name: KinToolkit Domain Security
  slug: kintoolkit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: kintoolkit-com
tags:
- Healthcare
- Dosage Calculator
- Pediatrics
- Medication
website: https://kintoolkit.com/
---
