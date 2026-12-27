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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Témoin public Agentic Access
  operation_count: 13
  slug: temoinpublic-fr-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://temoinpublic.fr
  baseurl_source: declared
  description: The Dater API from Témoin public — 4 operation(s) for dater.
  name: Témoin public Dater API
  slug: temoinpublic-fr-dater-api
- baseURL: https://temoinpublic.fr
  baseurl_source: declared
  description: The Lire API from Témoin public — 5 operation(s) for lire.
  name: Témoin public Lire API
  slug: temoinpublic-fr-lire-api
- baseURL: https://temoinpublic.fr
  baseurl_source: declared
  description: The Registre API from Témoin public — 3 operation(s) for registre.
  name: Témoin public Registre API
  slug: temoinpublic-fr-registre-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/temoinpublic-fr/agentic-access/temoinpublic-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/temoinpublic-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/temoinpublic-fr/rules/temoinpublic-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/temoinpublic-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/temoinpublic-fr/vocabulary/temoinpublic-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/temoinpublic-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/temoinpublic-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/temoinpublic-fr/errors/temoinpublic-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/temoinpublic-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/temoinpublic-fr/conformance/temoinpublic-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/temoinpublic-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/temoinpublic-fr/llms/temoinpublic-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/temoinpublic-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/temoinpublic-fr/mcp/temoinpublic-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/temoinpublic-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/temoinpublic-fr/hosts/temoinpublic-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/temoinpublic-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/temoinpublic-fr/vendors/temoinpublic-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/temoinpublic-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://temoinpublic.fr/mentions-legales
- group: docs
  title: ''
  type: APIReference
  url: https://temoinpublic.fr/documentation
- group: auth
  href: https://artifacts.apis.io/temoinpublic-fr/authentication/temoinpublic-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temoinpublic-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/temoinpublic-fr/security/temoinpublic-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temoinpublic-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://temoinpublic.fr/
created: '2026-11-26'
description: Témoin public provides a service to timestamp documents, proving their existence at a specific date without modification. Users can upload files or provide URLs, receive a receipt, and verify later. The platform serves public administrations, municipalities, editors, insurers, notaries, and personnel services, offering over 21,000 timestamps since October 2026.
layout: provider
mcp_servers:
- description: Remote MCP server at temoinpublic.fr.
  name: Témoin public MCP Server
  slug: temoinpublic-fr-mcp-yml
modified: '2026-11-26'
name: Témoin public
nav: Providers
network: true
overview: 'Témoin public publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Dater API, Lire API, and Registre API. Tagged areas include Public Records, Timestamping, Document Verification, French Service, and Government.


  The Témoin public catalog on APIs.io includes 1 Spectral governance ruleset.


  Témoin public''s developer surface includes API reference, authentication, and 13 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Témoin public API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: temoinpublic-fr-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.3
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 50.9
    developer_ergonomics: 20.3
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Témoin public Authentication
  slug: temoinpublic-fr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Témoin public Domain Security
  slug: temoinpublic-fr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: example
  slug: temoinpublic-fr-example
  url: https://artifacts.apis.io/temoinpublic-fr/skills/temoinpublic-fr-example.md
slug: temoinpublic-fr
tags:
- Public Records
- Timestamping
- Document Verification
- French Service
- Government
website: https://temoinpublic.fr/
---
