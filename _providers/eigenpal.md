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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 0
  name: Eigenpal Agentic Access
  operation_count: 108
  slug: eigenpal-agentic-access
  summary_line: 108 operations · 54 acting
api_count: 2
apis:
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Authenticate and inspect the current API context.
  name: Eigenpal Metadata API
  slug: eigenpal-metadata-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Record human review verdicts, manage corrected outputs, and monitor review health.
  name: Eigenpal Reviews API
  slug: eigenpal-reviews-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Start, monitor, retry, review, and debug automation runs, including artifacts.
  name: Eigenpal Runs API
  slug: eigenpal-runs-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Create and manage outbound email servers for workflow mail. Secrets are encrypted at rest and never returned.
  name: Eigenpal Email servers API
  slug: eigenpal-email-servers-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Create and organize workflow and template folders. Deleting a folder unfiles contained workflows or templates and does not delete them.
  name: Eigenpal Folders API
  slug: eigenpal-folders-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: The Human reviews API from Eigenpal — 6 operation(s) for human reviews.
  name: Eigenpal Human reviews API
  slug: eigenpal-human-reviews-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: List text, vision, and OCR models configured for the current tenant environment. This is a catalog inventory, not a live provider health probe.
  name: Eigenpal Models API
  slug: eigenpal-models-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Upload, inspect, version, download, and delete tenant-scoped DOCX and XLSX templates.
  name: Eigenpal Templates API
  slug: eigenpal-templates-api
- baseURL: https://api.eigenpal.com
  baseurl_source: declared
  description: 'Replace personal data in documents with realistic fake values, in batches: upload, review each proposed change, download the copies. A batch is private to the person who created it and is deleted auto'
  name: Eigenpal Anonymizer API
  slug: eigenpal-anonymizer-api
- baseURL: https://api.eigenpal.com
  baseurl_source: declared
  description: Inspect runnable workflow and agent automations, their versions, triggers, and source sync state. Move YAML workflows between folders and delete automations.
  name: Eigenpal Automations API
  slug: eigenpal-automations-api
- baseURL: https://api.eigenpal.com
  baseurl_source: declared
  description: Manage datasets, examples, evaluators, experiment batches, evaluator scores, and run promotion workflows.
  name: Eigenpal Evaluation API
  slug: eigenpal-evaluation-api
- baseURL: https://api.eigenpal.com
  baseurl_source: declared
  description: Upload reusable files for later run or dataset use.
  name: Eigenpal Files API
  slug: eigenpal-files-api
- baseURL: https://api.eigenpal.com
  baseurl_source: declared
  description: Release a project, roll it back, and see where it runs. A release is one Git tag (`v1.4.0`, or `<folder>/v1.4.0` for a project in a folder) on a build that went live; its number identifies all automat
  name: Eigenpal Projects API
  slug: eigenpal-projects-api
- baseURL: https://api.eigenpal.com
  baseurl_source: declared
  description: Routes say, for each environment, which repository, branch and folder its projects live in; owners and admins add them, with the Git tokens they need. Tokens are encrypted at rest and never returned.
  name: Eigenpal Promotion API
  slug: eigenpal-promotion-api
- baseURL: https://api.eigenpal.com
  baseurl_source: declared
  description: 'Set, list and delete organization-wide and project variables by name. Secret values are write-only: they are stored encrypted and never returned.'
  name: Eigenpal Variables API
  slug: eigenpal-variables-api
artifact_total: 71
asyncapis:
- description: ''
  name: Eigenpal Webhooks
  slug: eigenpal-webhooks
collections:
- collection_type: open
  name: Eigenpal Automations API
  slug: open-eigenpal-automations-api
- collection_type: open
  name: Eigenpal Automations Evaluation API
  slug: open-eigenpal-evaluation-api
- collection_type: open
  name: Eigenpal Automations Files API
  slug: open-eigenpal-files-api
- collection_type: open
  name: Eigenpal Automations Metadata API
  slug: open-eigenpal-metadata-api
- collection_type: open
  name: Eigenpal Automations Runs API
  slug: open-eigenpal-runs-api
common:
- group: design
  href: https://artifacts.apis.io/eigenpal/rules/eigenpal-rules.yml
  title: ''
  type: Spectral
  url: rules/eigenpal-rules.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/json-ld/eigenpal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eigenpal-context.jsonld
- group: design
  href: https://artifacts.apis.io/eigenpal/vocabulary/eigenpal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eigenpal-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/eigenpal/a2a/eigenpal-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/eigenpal-a2a.yml
- group: other
  href: https://artifacts.apis.io/eigenpal/hosts/eigenpal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eigenpal-hosts.yml
- group: build
  href: https://artifacts.apis.io/eigenpal/integrations/eigenpal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eigenpal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eigenpal/vendors/eigenpal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eigenpal-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eigenpal.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eigenpal.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eigenpal.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.eigenpal.com/blog
- group: other
  href: https://artifacts.apis.io/eigenpal/capabilities/eigenpal-capability-edges.yml
  title: Eigenpal Business Capability Map
  type: X-CapabilityMap
  url: capabilities/eigenpal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/agentic-access/eigenpal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eigenpal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eigenpal/security/eigenpal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eigenpal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eigenpal/authentication/eigenpal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eigenpal-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.eigenpal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eigenpal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.eigenpal.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.eigenpal.com/guides/first-workflow
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eigenpal
- group: company
  title: ''
  type: Website
  url: https://www.eigenpal.com/
- group: other
  title: ''
  type: X
  url: https://x.com/eigenpal
- group: build
  href: https://artifacts.apis.io/eigenpal/packages/eigenpal-packages.yml
  title: ''
  type: Packages
  url: packages/eigenpal-packages.yml
- group: build
  href: https://artifacts.apis.io/eigenpal/packages/eigenpal-packages.yml
  title: ''
  type: SDKs
  url: packages/eigenpal-packages.yml
- group: build
  href: https://artifacts.apis.io/eigenpal/cli/eigenpal-cli.yml
  title: ''
  type: CLI
  url: cli/eigenpal-cli.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/conventions/eigenpal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eigenpal-conventions.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/conventions/eigenpal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eigenpal-conventions.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/errors/eigenpal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eigenpal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/lifecycle/eigenpal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eigenpal-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eigenpal.com
- group: operate
  href: https://artifacts.apis.io/eigenpal/changelog/eigenpal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eigenpal-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.eigenpal.com/changelog
- group: design
  href: https://artifacts.apis.io/eigenpal/conformance/eigenpal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eigenpal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/mcp/eigenpal-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eigenpal-mcp.yml
- group: other
  href: https://artifacts.apis.io/eigenpal/overlays/eigenpal-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eigenpal-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/eigenpal/data-model/eigenpal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eigenpal-data-model.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/asyncapi/eigenpal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eigenpal-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/llms/eigenpal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eigenpal-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/docx-template-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/docx-editor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/docx-editor-mcp-app
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/automations
created: '2026-07-17'
description: EigenPal is an AI document-automation platform that replaces manual document reading and data entry for enterprises. Teams build directed graphs of typed steps (workflows) or Git-backed agents that parse, extract, classify, transform, and route data from messy scans, handwritten forms, invoices, KYC documents, claims, shipping forms, contracts, and receipts. Workflows are authored as plain files, evaluated against datasets with automated scoring before going live, and deployed on-prem or in the cloud. A public REST API, TypeScript and Python SDKs, and a CLI let developers start and monitor runs, manage files and datasets, collect human reviews, run evaluation experiments, and receive signed run-lifecycle webhooks.
image: https://www.eigenpal.com/og-image.png
json_schemas:
- name: AuthCheckResponse
  property_count: 10
  slug: eigenpal-auth-check-response
- name: CreateEmailServerRequest
  property_count: 0
  slug: eigenpal-create-email-server-request
- name: CreateFolderRequest
  property_count: 3
  slug: eigenpal-create-folder-request
- name: CreatedTemplate
  property_count: 14
  slug: eigenpal-created-template
- name: DeleteFolderResponse
  property_count: 2
  slug: eigenpal-delete-folder-response
- name: EmailServer
  property_count: 0
  slug: eigenpal-email-server
- name: ExperimentDetail
  property_count: 18
  slug: eigenpal-experiment-detail
- name: ExtractorCalibration
  property_count: 11
  slug: eigenpal-extractor-calibration
- name: Folder
  property_count: 8
  slug: eigenpal-folder
- name: HumanReviewApproveResponse
  property_count: 1
  slug: eigenpal-human-review-approve-response
- name: HumanReviewFieldResponse
  property_count: 1
  slug: eigenpal-human-review-field-response
- name: HumanReviewListResponse
  property_count: 2
  slug: eigenpal-human-review-list-response
- name: HumanReviewRejectResponse
  property_count: 1
  slug: eigenpal-human-review-reject-response
- name: HumanReviewTaskDetail
  property_count: 38
  slug: eigenpal-human-review-task-detail
- name: HumanReviewTaskResponse
  property_count: 1
  slug: eigenpal-human-review-task-response
- name: ListEmailServersResponse
  property_count: 4
  slug: eigenpal-list-email-servers-response
- name: ListFoldersResponse
  property_count: 0
  slug: eigenpal-list-folders-response
- name: ListModelsResponse
  property_count: 2
  slug: eigenpal-list-models-response
- name: ListTemplatesResponse
  property_count: 2
  slug: eigenpal-list-templates-response
- name: ParsingReadiness
  property_count: 6
  slug: eigenpal-parsing-readiness
- name: ProjectStatus
  property_count: 13
  slug: eigenpal-project-status
- name: PromoteRunRequest
  property_count: 1
  slug: eigenpal-promote-run-request
- name: PromoteRunResponse
  property_count: 4
  slug: eigenpal-promote-run-response
- name: RunAccepted
  property_count: 4
  slug: eigenpal-run-accepted
- name: RunCancelResponse
  property_count: 5
  slug: eigenpal-run-cancel-response
- name: RunReviewExpectedArtifacts
  property_count: 1
  slug: eigenpal-run-review-expected-artifacts
- name: RunReviewExpectedFileCopyRequest
  property_count: 2
  slug: eigenpal-run-review-expected-file-copy-request
- name: RunReviewHealthResponse
  property_count: 5
  slug: eigenpal-run-review-health-response
- name: RunReviewRequest
  property_count: 5
  slug: eigenpal-run-review-request
- name: Run
  property_count: 34
  slug: eigenpal-run
- name: RunStartBody
  property_count: 6
  slug: eigenpal-run-start-body
- name: RunStartMultipartRequest
  property_count: 5
  slug: eigenpal-run-start-multipart-request
- name: RunTraceResponse
  property_count: 1
  slug: eigenpal-run-trace-response
- name: TemplateFileReferenceRequest
  property_count: 4
  slug: eigenpal-template-file-reference-request
- name: TemplateReplaceRequest
  property_count: 1
  slug: eigenpal-template-replace-request
- name: Template
  property_count: 13
  slug: eigenpal-template
- name: TemplateStagingRequest
  property_count: 2
  slug: eigenpal-template-staging-request
- name: TestEmailServerRequest
  property_count: 1
  slug: eigenpal-test-email-server-request
- name: TestEmailServerResponse
  property_count: 0
  slug: eigenpal-test-email-server-response
- name: UpdateEmailServerRequest
  property_count: 0
  slug: eigenpal-update-email-server-request
- name: UpdateFolderRequest
  property_count: 2
  slug: eigenpal-update-folder-request
- name: VerificationSubmit
  property_count: 9
  slug: eigenpal-verification-submit
jsonld:
- class_count: 120
  name: Eigenpal Context
  property_count: 244
  slug: eigenpal-context
layout: provider
modified: '2026-10-06'
name: Eigenpal
nav: Providers
network: true
overview: 'Eigenpal publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Metadata API, Reviews API, Runs API, and 12 more. Tagged areas include Company, Document Processing, Artificial Intelligence, Workflow Automation, and Machine Learning.


  The Eigenpal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Eigenpal''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, CLI, changelog, and 37 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Eigenpal API Rules
  rule_count: 72
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 15
  slug: eigenpal-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 53.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.39
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.4
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 40.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/eigenpal/eigenpal-2026-07-25T213002.png
security:
- kind: authentication
  name: Eigenpal Authentication
  slug: eigenpal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eigenpal Domain Security
  slug: eigenpal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: evaluate-an-eigenpal-automation-eval-first
  slug: eigenpal-evaluate-an-automation
  url: https://artifacts.apis.io/eigenpal/skills/eigenpal-evaluate-an-automation.md
- name: review-production-runs-and-feed-fixes-back
  slug: eigenpal-review-and-improve-runs
  url: https://artifacts.apis.io/eigenpal/skills/eigenpal-review-and-improve-runs.md
- name: run-an-eigenpal-workflow-on-a-document
  slug: eigenpal-run-a-workflow
  url: https://artifacts.apis.io/eigenpal/skills/eigenpal-run-a-workflow.md
slug: eigenpal
tags:
- Company
- Document Processing
- Artificial Intelligence
- Workflow Automation
- Machine Learning
- Data Extraction
- OCR
- Developer Tools
- Enterprise
website: https://www.eigenpal.com/
---
