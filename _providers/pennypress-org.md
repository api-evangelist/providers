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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Penny Press Agentic Access
  operation_count: 119
  slug: pennypress-org-agentic-access
  summary_line: 119 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.pennypress.org
  baseurl_source: declared
  description: 'HTTP API for the Scribed writing vault and LitWit notary: free catalog and human reading routes, x402-priced machine reads of essays, audio, Lexicon and Common Cents, and LitWit attestation and free v'
  name: Penny Press Scribed API
  slug: scribed-api
- description: Keyless remote MCP server over streamable HTTP exposing essay listing, payment details, Lexicon lookup, Common Cents and LitWit verification and attestation info.
  name: Penny Press MCP Server
  slug: mcp
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/pennypress-org/agentic-access/pennypress-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pennypress-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pennypress-org/plans/pennypress-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pennypress-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pennypress-org/rules/pennypress-org-rules.yml
  title: ''
  type: Spectral
  url: rules/pennypress-org-rules.yml
- group: design
  href: https://artifacts.apis.io/pennypress-org/json-ld/pennypress-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pennypress-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/pennypress-org/vocabulary/pennypress-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pennypress-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pennypress-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pennypress-org/data-model/pennypress-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pennypress-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/pennypress-org/errors/pennypress-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pennypress-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pennypress-org/conformance/pennypress-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pennypress-org-conformance.yml
- group: build
  href: https://artifacts.apis.io/pennypress-org/mcp/pennypress-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pennypress-org-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/pennypress-org/integrations/pennypress-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pennypress-org-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/pennypress-org/packages/pennypress-org-packages.yml
  title: ''
  type: SDKs
  url: packages/pennypress-org-packages.yml
- group: build
  href: https://artifacts.apis.io/pennypress-org/packages/pennypress-org-packages.yml
  title: ''
  type: Packages
  url: packages/pennypress-org-packages.yml
- group: auth
  href: https://artifacts.apis.io/pennypress-org/authentication/pennypress-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pennypress-org-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pennypress-org/llms/pennypress-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pennypress-org-llms.txt
- group: other
  href: https://artifacts.apis.io/pennypress-org/a2a/pennypress-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pennypress-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pennypress-org/mcp/pennypress-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pennypress-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pennypress-org/well-known/pennypress-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pennypress-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/pennypress-org/hosts/pennypress-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pennypress-org-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.pennypress.org/changelog
- group: auth
  href: https://artifacts.apis.io/pennypress-org/security/pennypress-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennypress-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pennypress.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pennypress.org/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/con-scribe
created: '2026-11-20'
description: 'Penny Press (www.pennypress.org) runs Scribed, a pseudonymous pay-per-read writing vault of essays, fragments and ensembles on freedom, truth and the structures people live inside. It is free for humans in the browser and priced in pennies for machines: paid reads, the author-defined Lexicon dataset, the Common Cents quotations and LitWit, a timestamping notary for SHA-256 fingerprints of written work, are gated by x402 micropayments in USDC on Base with no accounts or API keys. It publishes an OpenAPI with per-route 402 responses, a keyless remote MCP server, agent skills and a Python package.'
jsonld:
- class_count: 2
  name: Pennypress Org Context
  property_count: 6
  slug: pennypress-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.pennypress.org over streamable HTTP; 7 tools listed.
  name: Penny Press MCP server
  slug: penny-press-mcp-server
modified: '2026-12-17'
name: Penny Press
nav: Providers
network: true
overview: 'Penny Press publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Scribed API, and 1 more. Tagged areas include Company, Essays, Open Data, Freedom, and Education.


  The Penny Press catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Penny Press'' developer surface includes authentication, changelog, documentation, and 21 more developer resources.'
plans:
- name: Penny Press Plans Pricing
  plan_count: 8
  slug: pennypress-org-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Penny Press Rate Limits
  slug: pennypress-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Penny Press API Rules
  rule_count: 35
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 3
  slug: pennypress-org-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 49.6
    developer_ergonomics: 34.9
    discoverability: 81.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Penny Press Authentication
  slug: pennypress-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Penny Press Domain Security
  slug: pennypress-org-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: pennypress-org-litwit-skill
  slug: pennypress-org-litwit-skill
  url: https://artifacts.apis.io/pennypress-org/skills/pennypress-org-litwit-skill.md
- name: pennypress-org-penny-press-skill
  slug: pennypress-org-penny-press-skill
  url: https://artifacts.apis.io/pennypress-org/skills/pennypress-org-penny-press-skill.md
slug: pennypress-org
tags:
- Company
- Essays
- Open Data
- Freedom
- Education
website: https://pennypress.org/
---
