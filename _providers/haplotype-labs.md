---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Haplotype Labs Agentic Access
  operation_count: 45
  slug: haplotype-labs-agentic-access
  summary_line: 45 operations · 23 acting
api_count: 2
apis:
- description: 'Remote, stateless MCP server at https://api.haplotype.ai/mcp that lets approved third-party apps read a user''s wallet (samples, genotypes, variants, polygenic scores, reports, biobank requests) after '
  name: Haplotype Wallet MCP Server
  slug: haplotype-wallet-mcp
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The billing API from Haplotype Labs, for billing.
  name: Haplotype Labs Billing API
  slug: haplotype-labs-billing-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The biobank API from Haplotype Labs, for biobank.
  name: Haplotype Labs Biobank API
  slug: haplotype-labs-biobank-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The chat API from Haplotype Labs, for chat.
  name: Haplotype Labs Chat API
  slug: haplotype-labs-chat-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The connect API from Haplotype Labs, for connect.
  name: Haplotype Labs Connect API
  slug: haplotype-labs-connect-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The feature API from Haplotype Labs, for feature.
  name: Haplotype Labs Feature API
  slug: haplotype-labs-feature-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The file API from Haplotype Labs, for file.
  name: Haplotype Labs File API
  slug: haplotype-labs-file-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The member API from Haplotype Labs, for member.
  name: Haplotype Labs Member API
  slug: haplotype-labs-member-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The meta API from Haplotype Labs, for meta.
  name: Haplotype Labs Meta API
  slug: haplotype-labs-meta-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The pgs API from Haplotype Labs, for pgs.
  name: Haplotype Labs Pgs API
  slug: haplotype-labs-pgs-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The report API from Haplotype Labs, for report.
  name: Haplotype Labs Report API
  slug: haplotype-labs-report-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The sample API from Haplotype Labs, for sample.
  name: Haplotype Labs Sample API
  slug: haplotype-labs-sample-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The support API from Haplotype Labs, for support.
  name: Haplotype Labs Support API
  slug: haplotype-labs-support-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The upload API from Haplotype Labs, for upload.
  name: Haplotype Labs Upload API
  slug: haplotype-labs-upload-api
- baseURL: https://api.haplotype.ai
  baseurl_source: declared
  description: The user API from Haplotype Labs, for user.
  name: Haplotype Labs User API
  slug: haplotype-labs-user-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/haplotype-labs/agentic-access/haplotype-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/haplotype-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/rules/haplotype-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/haplotype-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/json-ld/haplotype-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/haplotype-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/haplotype-labs/vocabulary/haplotype-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/haplotype-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/haplotype-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/data-model/haplotype-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/haplotype-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/components/haplotype-labs-components.yml
  title: ''
  type: Components
  url: components/haplotype-labs-components.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/conventions/haplotype-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/haplotype-labs-conventions.yml
- group: start
  href: https://artifacts.apis.io/haplotype-labs/sandbox/haplotype-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/haplotype-labs-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/haplotype-labs/scopes/haplotype-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/haplotype-labs-scopes.yml
- group: operate
  href: https://artifacts.apis.io/haplotype-labs/lifecycle/haplotype-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/haplotype-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/lifecycle/haplotype-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/haplotype-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/errors/haplotype-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/haplotype-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/errors/haplotype-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/haplotype-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/haplotype-labs/conformance/haplotype-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/haplotype-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/haplotype-labs/overlays/haplotype-labs-wallet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/haplotype-labs-wallet-overlay.yaml
- group: build
  href: https://artifacts.apis.io/haplotype-labs/mcp/haplotype-labs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/haplotype-labs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/haplotype-labs/mcp/haplotype-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/haplotype-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/haplotype-labs/well-known/haplotype-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haplotype-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/haplotype-labs/hosts/haplotype-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haplotype-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/haplotype-labs/integrations/haplotype-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/haplotype-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/haplotype-labs/vendors/haplotype-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haplotype-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/haplotype-labs/packages/haplotype-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/haplotype-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/haplotype-labs/packages/haplotype-labs-packages.yml
  title: ''
  type: Packages
  url: packages/haplotype-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/haplotype-labs/authentication/haplotype-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/haplotype-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/haplotype-labs/security/haplotype-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haplotype-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.haplotypelabs.com/
- group: company
  title: ''
  type: About
  url: https://www.haplotypelabs.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.haplotypelabs.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.haplotypelabs.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/haplotypelabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/haplotype-labs/
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/haplotype-labs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.haplotype.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.haplotype.ai/developers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.haplotype.ai/terms/
created: '2026-12-16'
description: 'Haplotype Labs, Inc. builds SaaS technology and community for advanced population genetics, describing its mission as "Advanced population genetics: simplified." Founded in 2024 and backed by Y Combinator (Winter 2024 batch, "Personalized prevention using genetics and AI"), it aims to improve human healthspan through more secure, accessible and sophisticated population genetics software and polygenic risk scores: reducing sequencing costs, predicting, detecting and preventing disease with polygenic risk models, and replacing bespoke software pipelines. Its public GitHub organization publishes polygenic score tooling (a PGS Catalog calculator fork, pygscatalog, the HAPTIC phasing package) and example apps that connect to Haplotype Wallet over OAuth and MCP.'
image: https://cdn.prod.website-files.com/65b73d0f7db264a75d5a321b/65c0549da0848dd2b20e840b_Haplotype%20Labs%20Logo%20256.png
json_schemas:
- name: BiobankRequestDetail
  property_count: 10
  slug: haplotype-labs-biobank-request-detail
- name: BiobankSubmitRequest
  property_count: 4
  slug: haplotype-labs-biobank-submit-request
- name: RunResponse
  property_count: 8
  slug: haplotype-labs-run-response
- name: SampleDetailResponse
  property_count: 16
  slug: haplotype-labs-sample-detail-response
- name: SampleSummaryResponse
  property_count: 11
  slug: haplotype-labs-sample-summary-response
- name: UserInfoResponse
  property_count: 22
  slug: haplotype-labs-user-info-response
- name: Haplotype Labs Wallet Connect Contract
  property_count: 0
  slug: haplotype-labs-wallet-connect-contract
- name: Haplotype Labs Wallet Mcp Tools
  property_count: 0
  slug: haplotype-labs-wallet-mcp-tools
jsonld:
- class_count: 71
  name: Haplotype Labs Context
  property_count: 183
  slug: haplotype-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.haplotype.ai over streamable HTTP requiring OAuth; 24 tools listed.
  name: Haplotype Wallet MCP Server
  slug: haplotype-wallet-mcp-server
modified: '2026-12-16'
name: Haplotype Labs
nav: Providers
network: true
overview: 'Haplotype Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Billing API, Biobank API, Chat API, and 12 more. Tagged areas include Company, Genetics, Genomics, Population Genetics, and Polygenic Risk Scores.


  The Haplotype Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Haplotype Labs'' developer surface includes sandbox, authentication, support, documentation, and 32 more developer resources.'
plans:
- name: Haplotype Labs Plans Pricing
  plan_count: 0
  slug: haplotype-labs-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Haplotype Labs Rate Limits
  slug: haplotype-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Haplotype Labs API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: haplotype-labs-rules
scopes:
- name: Haplotype Labs Scopes
  scope_count: 7
  slug: haplotype-labs-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 12.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.38
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.2
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 50.6
    discoverability: 68.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Haplotype Labs Authentication
  slug: haplotype-labs-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Haplotype Labs Domain Security
  slug: haplotype-labs-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: haplotype-labs-ask-the-biobank
  slug: haplotype-labs-ask-the-biobank
  url: https://artifacts.apis.io/haplotype-labs/skills/haplotype-labs-ask-the-biobank.md
- name: haplotype-labs-compute-a-polygenic-score
  slug: haplotype-labs-compute-a-polygenic-score
  url: https://artifacts.apis.io/haplotype-labs/skills/haplotype-labs-compute-a-polygenic-score.md
- name: haplotype-labs-read-a-sample-report
  slug: haplotype-labs-read-a-sample-report
  url: https://artifacts.apis.io/haplotype-labs/skills/haplotype-labs-read-a-sample-report.md
slug: haplotype-labs
tags:
- Company
- Genetics
- Genomics
- Population Genetics
- Polygenic Risk Scores
- Healthcare
- Bioinformatics
- Y Combinator
website: https://www.haplotypelabs.com/
---
