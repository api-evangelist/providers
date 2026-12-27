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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Vespper Agentic Access
  operation_count: 2
  slug: vespper-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server (vespper-docx-mcp, Streamable HTTP) exposing read_document, search_document and edit_document tools over short-lived document sessions opened at the session endpoi
  name: Vespper DOCX MCP
  slug: vespper-docx-mcp
- baseURL: https://api.vespper.com
  baseurl_source: declared
  description: The docx API from Vespper, for docx.
  name: Vespper Docx API
  slug: vespper-docx-api
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/vespper/integrations/vespper-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vespper-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/vespper/agentic-access/vespper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vespper-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vespper/plans/vespper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vespper-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vespper/rules/vespper-rules.yml
  title: ''
  type: Spectral
  url: rules/vespper-rules.yml
- group: design
  href: https://artifacts.apis.io/vespper/json-ld/vespper-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vespper-context.jsonld
- group: design
  href: https://artifacts.apis.io/vespper/vocabulary/vespper-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vespper-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vespper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vespper/data-model/vespper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vespper-data-model.yml
- group: design
  href: https://artifacts.apis.io/vespper/conventions/vespper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vespper-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vespper/security/vespper-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vespper-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vespper/errors/vespper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vespper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vespper/conformance/vespper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vespper-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vespper/llms/vespper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vespper-llms.txt
- group: other
  href: https://artifacts.apis.io/vespper/a2a/vespper-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vespper-a2a.yml
- group: build
  href: https://artifacts.apis.io/vespper/mcp/vespper-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vespper-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vespper/mcp/vespper-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vespper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vespper/well-known/vespper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vespper-well-known.yml
- group: other
  href: https://artifacts.apis.io/vespper/hosts/vespper-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vespper-hosts.yml
- group: other
  href: https://artifacts.apis.io/vespper/vendors/vespper-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vespper-vendors.yml
- group: build
  href: https://artifacts.apis.io/vespper/packages/vespper-packages.yml
  title: ''
  type: SDKs
  url: packages/vespper-packages.yml
- group: build
  href: https://artifacts.apis.io/vespper/packages/vespper-packages.yml
  title: ''
  type: Packages
  url: packages/vespper-packages.yml
- group: auth
  href: https://artifacts.apis.io/vespper/authentication/vespper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vespper-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vespper/security/vespper-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vespper-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vespper/security/vespper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vespper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vespper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vespper.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vespper.com/primitives/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vespper.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vespper.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.vespper.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vespperhq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vespper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vespper.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.vespper.com/login
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/vesppercommunity/shared_invite/zt-44ur3mke8-PM0uI6PnP4ctL~Zk28MzZA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vespper
- group: other
  title: ''
  type: X
  url: https://x.com/vespperdotcom
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vespper.com/privacy
created: '2026-12-24'
description: Vespper (Vespper Inc., backed by Y Combinator) builds document infrastructure that lets AI agents read, search and edit Microsoft Word (.docx) files. Its hosted DOCX MCP server exposes Word documents to agents as high-fidelity HTML and reconciles the agent's edits back into the original DOCX as Word tracked changes, with document sessions, a REST DOCX API, Python and TypeScript SDKs, a local stdio MCP server (vespper-mcp) for assistants such as Claude Code and Cursor, and live-editing add-ins for Word and ONLYOFFICE.
json_schemas:
- name: Body_edit_docx_v1_docx_edit_post
  property_count: 3
  slug: vespper-body-edit-docx-v1-docx-edit-post
- name: Body_read_docx_v1_docx_read_post
  property_count: 1
  slug: vespper-body-read-docx-v1-docx-read-post
jsonld:
- class_count: 4
  name: Vespper Context
  property_count: 9
  slug: vespper-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vespper.com requiring an API key; 3 tools listed.
  name: Vespper DOCX MCP
  slug: vespper-docx-mcp
modified: '2026-12-24'
name: Vespper
nav: Providers
network: true
overview: 'Vespper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Docx API, and 1 more. Tagged areas include Company, Documents, Microsoft Word, DOCX, and MCP.


  The Vespper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vespper''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: Vespper Plans Pricing
  plan_count: 3
  slug: vespper-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Vespper Rate Limits
  slug: vespper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Vespper API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: vespper-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.3
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 60.5
    discoverability: 71.7
    operational_transparency: 14.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vespper Authentication
  slug: vespper-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vespper Domain Security
  slug: vespper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vespper Vulnerability Disclosure
  slug: vespper-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: vespper
  slug: vespper
  url: https://artifacts.apis.io/vespper/skills/vespper.md
slug: vespper
tags:
- Company
- Documents
- Microsoft Word
- DOCX
- MCP
- AI Agents
- Document Editing
- Tracked Changes
website: https://www.vespper.com/
---
