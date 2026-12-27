---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.outerport.com
  baseurl_source: declared
  description: 'REST API for uploading and processing documents (OCR and layout detection), managing tags, collaborators and retention policies, generating flowchart components from images, asking AI questions about '
  name: Outerport API
  slug: outerport-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/outerport/rate-limits/outerport-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/outerport-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/outerport/rules/outerport-rules.yml
  title: ''
  type: Spectral
  url: rules/outerport-rules.yml
- group: design
  href: https://artifacts.apis.io/outerport/json-ld/outerport-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outerport-context.jsonld
- group: design
  href: https://artifacts.apis.io/outerport/vocabulary/outerport-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outerport-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/outerport/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/outerport/data-model/outerport-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outerport-data-model.yml
- group: build
  href: https://artifacts.apis.io/outerport/cli/outerport-cli.yml
  title: ''
  type: CLI
  url: cli/outerport-cli.yml
- group: design
  href: https://artifacts.apis.io/outerport/conventions/outerport-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outerport-conventions.yml
- group: auth
  href: https://artifacts.apis.io/outerport/authentication/outerport-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outerport-authentication.yml
- group: design
  href: https://artifacts.apis.io/outerport/errors/outerport-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/outerport-error-codes.yml
- group: design
  href: https://artifacts.apis.io/outerport/conformance/outerport-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outerport-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outerport/llms/outerport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outerport-llms.txt
- group: other
  href: https://artifacts.apis.io/outerport/a2a/outerport-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/outerport-a2a.yml
- group: build
  href: https://artifacts.apis.io/outerport/mcp/outerport-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/outerport-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/outerport/mcp/outerport-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outerport-mcp.yml
- group: agent
  href: https://artifacts.apis.io/outerport/well-known/outerport-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outerport-well-known.yml
- group: other
  href: https://artifacts.apis.io/outerport/hosts/outerport-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/outerport-hosts.yml
- group: build
  href: https://artifacts.apis.io/outerport/integrations/outerport-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/outerport-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/outerport/vendors/outerport-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/outerport-vendors.yml
- group: build
  href: https://artifacts.apis.io/outerport/packages/outerport-packages.yml
  title: ''
  type: SDKs
  url: packages/outerport-packages.yml
- group: build
  href: https://artifacts.apis.io/outerport/packages/outerport-packages.yml
  title: ''
  type: Packages
  url: packages/outerport-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.outerport.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.outerport.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.outerport.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.outerport.com/en/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.outerport.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/outerport
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outerport.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outerport.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@outerport.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/outerport
- group: other
  title: ''
  type: X
  url: https://x.com/outerport
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.outerport.com/privacy
- group: auth
  href: https://artifacts.apis.io/outerport/security/outerport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outerport-domain-security.yml
created: '2026-12-23'
description: 'Outerport (legal name Genban, Inc., San Francisco) builds AI agents for electrical and control design: its AI-driven virtual commissioning software compiles control-panel drawings, P&IDs, 3D panel layouts and bills of materials from one model, and simulates CAD, PLC and HMI together to verify designs before the factory acceptance test. Its invite-only developer platform exposes a REST API at api.outerport.com for document upload and parsing, AI question answering over documents, threads and job status, with first-party Python and TypeScript SDKs and an outerport command-line tool.'
image: https://www.outerport.com/images/og-studio.png
json_schemas:
- name: DeleteApiV0DocumentsDocumentidResponse
  property_count: 1
  slug: outerport-delete-api-v0-documents-documentid-response
- name: DeleteApiV0DocumentsDocumentidRetentionPoliciesRetentionpoli
  property_count: 1
  slug: outerport-delete-api-v0-documents-documentid-retention-policies-retentionpoli
- name: DeleteApiV0QuestionsQuestionidResponse
  property_count: 1
  slug: outerport-delete-api-v0-questions-questionid-response
- name: DeleteApiV0ThreadsThreadidQuestionsPositionPositionResponse
  property_count: 1
  slug: outerport-delete-api-v0-threads-threadid-questions-position-position-response
- name: GetApiV0DocumentsDocumentidRetentionPoliciesResponse
  property_count: 2
  slug: outerport-get-api-v0-documents-documentid-retention-policies-response
- name: GetApiV0DocumentsResponse
  property_count: 4
  slug: outerport-get-api-v0-documents-response
jsonld:
- class_count: 43
  name: Outerport Context
  property_count: 51
  slug: outerport-context
layout: provider
mcp_servers:
- description: Remote MCP server for the Outerport documentation site (served by the Mintlify-hosted docs at docs.outerport.com). Its initialize response names the server "Outerport" 1.0.0 and says it "provides sear
  name: Outerport documentation MCP server
  slug: outerport-documentation-mcp-server
modified: '2026-12-23'
name: Outerport
nav: Providers
network: true
overview: 'Outerport is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Commissioning, Industrial Systems, Electrical Design, Engineering Tools, and Document Processing.


  The Outerport catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Outerport''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 27 more developer resources.'
plans:
- name: Outerport Plans Pricing
  plan_count: 0
  slug: outerport-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Outerport Rate Limits
  slug: outerport-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Outerport API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: outerport-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Outerport Authentication
  slug: outerport-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Outerport Domain Security
  slug: outerport-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: outerport-create-document
  slug: outerport-create-document
  url: https://artifacts.apis.io/outerport/skills/outerport-create-document.md
slug: outerport
tags:
- Virtual Commissioning
- Industrial Systems
- Electrical Design
- Engineering Tools
- Document Processing
- Artificial Intelligence
- Heavy Industry
website: https://www.outerport.com/
---
