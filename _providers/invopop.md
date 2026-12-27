---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 1
  name: Invopop Agentic Access
  operation_count: 126
  slug: invopop-agentic-access
  summary_line: 126 operations · 66 acting · 1 human-in-the-loop
api_count: 18
apis:
- baseURL: https://api.invopop.com
  baseurl_source: declared
  description: The Access API from Invopop, for access.
  name: Invopop Access API
  slug: invopop-access-api
- baseURL: https://api.invopop.com
  baseurl_source: declared
  description: The Sequence API from Invopop, for sequence.
  name: Invopop Sequence API
  slug: invopop-sequence-api
- baseURL: https://api.invopop.com
  baseurl_source: declared
  description: The Silo API from Invopop, for silo.
  name: Invopop Silo API
  slug: invopop-silo-api
- baseURL: https://api.invopop.com
  baseurl_source: declared
  description: The Transform API from Invopop, for transform.
  name: Invopop Transform API
  slug: invopop-transform-api
- baseURL: https://api.invopop.com
  baseurl_source: declared
  description: The Utils API from Invopop, for utils.
  name: Invopop Utils API
  slug: invopop-utils-api
- baseURL: https://api.invopop.com
  baseurl_source: declared
  description: The Apps API from Invopop, for apps.
  name: Invopop Apps API
  slug: invopop-apps-api
artifact_total: 73
common:
- group: agent
  href: https://artifacts.apis.io/invopop/agentic-access/invopop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invopop-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invopop/plans/invopop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invopop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invopop/rules/invopop-rules.yml
  title: ''
  type: Spectral
  url: rules/invopop-rules.yml
- group: design
  href: https://artifacts.apis.io/invopop/json-ld/invopop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invopop-context.jsonld
- group: design
  href: https://artifacts.apis.io/invopop/vocabulary/invopop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invopop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/invopop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/invopop/data-model/invopop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invopop-data-model.yml
- group: build
  href: https://artifacts.apis.io/invopop/cli/invopop-cli.yml
  title: ''
  type: CLI
  url: cli/invopop-cli.yml
- group: design
  href: https://artifacts.apis.io/invopop/conventions/invopop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/invopop-conventions.yml
- group: design
  href: https://artifacts.apis.io/invopop/conventions/invopop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/invopop-conventions.yml
- group: start
  href: https://artifacts.apis.io/invopop/sandbox/invopop-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/invopop-sandbox.yml
- group: design
  href: https://artifacts.apis.io/invopop/lifecycle/invopop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invopop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invopop/errors/invopop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invopop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invopop/conformance/invopop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invopop-conformance.yml
- group: other
  href: https://artifacts.apis.io/invopop/overlays/invopop-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/invopop-access-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/invopop/llms/invopop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invopop-llms.txt
- group: other
  href: https://artifacts.apis.io/invopop/a2a/invopop-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/invopop-a2a.yml
- group: build
  href: https://artifacts.apis.io/invopop/mcp/invopop-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/invopop-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/invopop/mcp/invopop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/invopop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/invopop/well-known/invopop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invopop-well-known.yml
- group: other
  href: https://artifacts.apis.io/invopop/hosts/invopop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invopop-hosts.yml
- group: build
  href: https://artifacts.apis.io/invopop/integrations/invopop-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/invopop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/invopop/vendors/invopop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invopop-vendors.yml
- group: build
  href: https://artifacts.apis.io/invopop/packages/invopop-packages.yml
  title: ''
  type: SDKs
  url: packages/invopop-packages.yml
- group: build
  href: https://artifacts.apis.io/invopop/packages/invopop-packages.yml
  title: ''
  type: Packages
  url: packages/invopop-packages.yml
- group: auth
  href: https://artifacts.apis.io/invopop/authentication/invopop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invopop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/invopop/security/invopop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invopop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invopop.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://invopop.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.invopop.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.invopop.com/api-ref/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.invopop.com/get-started/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://console.invopop.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://invopop.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://invopop.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invopop
- group: operate
  title: ''
  type: StatusPage
  url: https://status.invopop.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.invopop.com/
- group: operate
  title: ''
  type: Support
  url: https://invopop.com/contact
- group: operate
  title: ''
  type: Community
  url: https://community.invopop.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invopop.com/legal-documents#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invopop.com/legal-documents#privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/invopop/
- group: other
  title: ''
  type: X
  url: https://x.com/goinvopop
created: '2026-12-09'
description: Invopop is invoicing infrastructure for global businesses, offering an eInvoicing, eReporting and tax-compliance API. Systems send each invoice in one standard open format (GOBL) and Invopop converts it into the format each destination country legally requires, delivers it to the relevant tax authority or network (including Peppol), and keeps those connections current as rules change. Businesses use it directly from their billing or ERP, and POS, ERP, marketplace and vertical SaaS platforms embed it white-label to offer compliant invoicing to their own customers. Backed by Y Combinator.
image: https://invopop.com/og/card.png?title=The+invoicing+infrastructure+for+global+businesses+%7C+Invopop&v=2
json_schemas:
- name: AccessAuthorizeEnrollment
  property_count: 4
  slug: invopop-access-authorize-enrollment
- name: AccessEnrollment
  property_count: 10
  slug: invopop-access-enrollment
- name: AccessOrg
  property_count: 6
  slug: invopop-access-org
- name: AccessUpdateWorkspace
  property_count: 3
  slug: invopop-access-update-workspace
- name: AccessWorkspace
  property_count: 7
  slug: invopop-access-workspace
- name: ConfirmResponse
  property_count: 3
  slug: invopop-confirm-response
- name: ContingencyResolution
  property_count: 6
  slug: invopop-contingency-resolution
- name: Document
  property_count: 11
  slug: invopop-document
- name: Enablement
  property_count: 1
  slug: invopop-enablement
- name: EndpointCreate
  property_count: 6
  slug: invopop-endpoint-create
- name: EndpointInput
  property_count: 6
  slug: invopop-endpoint-input
- name: Endpoint
  property_count: 10
  slug: invopop-endpoint
- name: IdentityUpload
  property_count: 2
  slug: invopop-identity-upload
- name: LookupResponse
  property_count: 2
  slug: invopop-lookup-response
- name: MigrateResponse
  property_count: 2
  slug: invopop-migrate-response
- name: MigrationAnswerResponse
  property_count: 5
  slug: invopop-migration-answer-response
- name: MigrationAnswer
  property_count: 2
  slug: invopop-migration-answer
- name: OTPSubmit
  property_count: 4
  slug: invopop-otpsubmit
- name: OwnershipUploadRequest
  property_count: 1
  slug: invopop-ownership-upload-request
- name: OwnershipUpload
  property_count: 1
  slug: invopop-ownership-upload
- name: ReportingPeriod
  property_count: 14
  slug: invopop-reporting-period
- name: ReportingSummary
  property_count: 5
  slug: invopop-reporting-summary
- name: Representative
  property_count: 4
  slug: invopop-representative
- name: ResolutionList
  property_count: 1
  slug: invopop-resolution-list
- name: Resolution
  property_count: 7
  slug: invopop-resolution
- name: RuleInput
  property_count: 1
  slug: invopop-rule-input
- name: Rule
  property_count: 8
  slug: invopop-rule
- name: SequenceCreateEntry
  property_count: 2
  slug: invopop-sequence-create-entry
- name: SequenceCreateSeries
  property_count: 8
  slug: invopop-sequence-create-series
- name: SequenceEntryCollection
  property_count: 3
  slug: invopop-sequence-entry-collection
- name: SequenceEntry
  property_count: 8
  slug: invopop-sequence-entry
- name: SequenceSeriesCollection
  property_count: 1
  slug: invopop-sequence-series-collection
- name: SequenceSeries
  property_count: 9
  slug: invopop-sequence-series
- name: SeriesListResponse
  property_count: 3
  slug: invopop-series-list-response
- name: Series
  property_count: 6
  slug: invopop-series
- name: SiloCreateEntry
  property_count: 8
  slug: invopop-silo-create-entry
- name: SiloEntry
  property_count: 21
  slug: invopop-silo-entry
- name: SiloFile
  property_count: 16
  slug: invopop-silo-file
- name: SiloQueryEntryCollection
  property_count: 12
  slug: invopop-silo-query-entry-collection
- name: SiloState
  property_count: 8
  slug: invopop-silo-state
- name: SiloUpdateEntry
  property_count: 5
  slug: invopop-silo-update-entry
- name: SIRENLookupResponse
  property_count: 4
  slug: invopop-sirenlookup-response
- name: TermsAcceptance
  property_count: 2
  slug: invopop-terms-acceptance
- name: TestSetSubmit
  property_count: 1
  slug: invopop-test-set-submit
- name: TransformCreateWorkflow
  property_count: 7
  slug: invopop-transform-create-workflow
- name: TransformJobCollection
  property_count: 5
  slug: invopop-transform-job-collection
- name: TransformJob
  property_count: 14
  slug: invopop-transform-job
- name: TransformUpdateWorkflow
  property_count: 5
  slug: invopop-transform-update-workflow
- name: TransformWorkflowCollection
  property_count: 5
  slug: invopop-transform-workflow-collection
- name: TransformWorkflow
  property_count: 14
  slug: invopop-transform-workflow
- name: UtilsPingResponse
  property_count: 1
  slug: invopop-utils-ping-response
- name: UtilsUuidResponse
  property_count: 2
  slug: invopop-utils-uuid-response
jsonld:
- class_count: 96
  name: Invopop Context
  property_count: 214
  slug: invopop-context
layout: provider
mcp_servers:
- description: Invopop documents a hosted Model Context Protocol server for its documentation at https://docs.invopop.com/mcp (Mintlify-hosted; search and read-only filesystem queries over the Invopop docs and OpenA
  name: Invopop MCP servers
  slug: invopop-mcp-servers
modified: '2026-12-09'
name: Invopop
nav: Providers
network: true
overview: 'Invopop publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Access API, Sequence API, Silo API, and 3 more. Tagged areas include Company, E-Invoicing, Invoicing, Tax Compliance, and E-Reporting.


  The Invopop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Invopop''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, signup flow, and 37 more developer resources.'
plans:
- name: Invopop Plans Pricing
  plan_count: 3
  slug: invopop-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Invopop Rate Limits
  slug: invopop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Invopop API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 6
    warn: 10
  slug: invopop-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.2
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 79.6
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Invopop Authentication
  slug: invopop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Invopop Domain Security
  slug: invopop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 7
skills:
- name: invopop-colombia-dian-enablement
  slug: invopop-colombia-dian-enablement
  url: https://artifacts.apis.io/invopop/skills/invopop-colombia-dian-enablement.md
- name: invopop-connect-configuration
  slug: invopop-connect-configuration
  url: https://artifacts.apis.io/invopop/skills/invopop-connect-configuration.md
- name: invopop-france-e-reporting
  slug: invopop-france-e-reporting
  url: https://artifacts.apis.io/invopop/skills/invopop-france-e-reporting.md
- name: invopop-france-onboarding
  slug: invopop-france-onboarding
  url: https://artifacts.apis.io/invopop/skills/invopop-france-onboarding.md
- name: invopop-germany-onboarding
  slug: invopop-germany-onboarding
  url: https://artifacts.apis.io/invopop/skills/invopop-germany-onboarding.md
- name: invopop-peppol-participant
  slug: invopop-peppol-participant
  url: https://artifacts.apis.io/invopop/skills/invopop-peppol-participant.md
- name: invopop
  slug: invopop-published-skill
  url: https://artifacts.apis.io/invopop/skills/invopop-published-skill.md
slug: invopop
tags:
- Company
- E-Invoicing
- Invoicing
- Tax Compliance
- E-Reporting
- Peppol
- Finance
- Fintech
website: https://invopop.com/
---
