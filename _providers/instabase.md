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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Instabase Agentic Access
  operation_count: 27
  slug: instabase-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- baseURL: https://aihub.instabase.com/api
  baseurl_source: declared
  description: The Audit API from Instabase — 1 operation(s) for audit.
  name: Instabase Audit API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log entries
    question: Who created or deleted user accounts in our Instabase organization?
  phrasing_ops: 1
  slug: instabase-audit-api
- baseURL: https://aihub.instabase.com/api
  baseurl_source: declared
  description: The Batches API from Instabase — 8 operation(s) for batches.
  name: Instabase Batches API
  phrasing_intents:
  - id: createBatch
    intent: Create a batch
    question: How do I create a batch to upload files into?
  - id: listBatches
    intent: List batches in a workspace
    question: Which batches have I uploaded to a workspace?
  - id: getBatch
    intent: Get a batch's information
    question: What do I know about a batch I created?
  - id: deleteBatch
    intent: Delete a batch and its files
    question: How do I delete a batch and everything in it?
  - id: listFiles
    intent: List the files in a batch
    question: Which files are in a batch?
  - id: addFileToBatch
    intent: Upload a file to a batch
    question: How do I upload a file into a batch?
  - id: deleteFileFromBatch
    intent: Delete a file from a batch
    question: How do I remove one file from a batch?
  - id: createMultipartUploadSession
    intent: Start a multipart upload for a large file
    question: How do I upload a file bigger than 10 MB into a batch?
  phrasing_ops: 11
  slug: instabase-batches-api
- baseURL: https://aihub.instabase.com/api
  baseurl_source: declared
  description: The Files API from Instabase — 1 operation(s) for files.
  name: Instabase Files API
  phrasing_intents:
  - id: readFile
    intent: Read a file in the AI Hub filesystem
    question: How do I read the contents of a file in the AI Hub filesystem?
  - id: writeFile
    intent: Create or overwrite a file in the AI Hub filesystem
    question: How do I create a file in the AI Hub filesystem?
  - id: getFileMetadata
    intent: Get metadata of a file or folder
    question: Is a given path a file or a folder?
  - id: deleteFileOrFolder
    intent: Delete a file or folder in the AI Hub filesystem
    question: How do I delete a file or folder from the AI Hub filesystem?
  phrasing_ops: 4
  slug: instabase-files-api
- baseURL: https://aihub.instabase.com/api
  baseurl_source: declared
  description: The Jobs API from Instabase — 1 operation(s) for jobs.
  name: Instabase Jobs API
  phrasing_intents:
  - id: jobStatus
    intent: Check the status of a file operation job
    question: Has my batch delete job finished?
  phrasing_ops: 1
  slug: instabase-jobs-api
- baseURL: https://aihub.instabase.com/api
  baseurl_source: declared
  description: The Runs API from Instabase — 4 operation(s) for runs.
  name: Instabase Runs API
  phrasing_intents:
  - id: runApp
    intent: Run an automation app
    question: How do I run an automation app by its name?
  - id: listRuns
    intent: List automation app runs
    question: Which automation app runs have I run?
  - id: runDeployment
    intent: Run a deployment
    question: How do I run an AI Hub deployment?
  - id: getRunStatus
    intent: Check an app run's status
    question: Is my automation app run finished?
  - id: deleteRun
    intent: Delete an app run
    question: How do I delete an automation app run?
  - id: getRunResults
    intent: Get results of a completed app run
    question: Where do I get the results of a completed automation app run?
  phrasing_ops: 6
  slug: instabase-runs-api
- baseURL: https://aihub.instabase.com/api
  baseurl_source: declared
  description: The Secrets API from Instabase — 1 operation(s) for secrets.
  name: Instabase Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List AI Hub secrets
    question: Which AI Hub secrets are available to my workspace?
  - id: createSecret
    intent: Create an AI Hub secret
    question: How do I add a new secret to AI Hub?
  - id: updateSecret
    intent: Update an AI Hub secret
    question: Can I rotate the value of an existing secret?
  - id: deleteSecret
    intent: Delete an AI Hub secret
    question: How do I remove a secret from AI Hub?
  phrasing_ops: 4
  slug: instabase-secrets-api
artifact_total: 23
asyncapis:
- description: ''
  name: Instabase Webhooks
  slug: instabase-webhooks
collections:
- collection_type: open
  name: AI Hub Audit API
  slug: open-instabase-audit-api
- collection_type: open
  name: AI Hub Audit Batches API
  slug: open-instabase-batches-api
- collection_type: open
  name: AI Hub Audit Files API
  slug: open-instabase-files-api
- collection_type: open
  name: AI Hub Audit Jobs API
  slug: open-instabase-jobs-api
- collection_type: open
  name: AI Hub Audit Runs API
  slug: open-instabase-runs-api
- collection_type: open
  name: AI Hub Audit Secrets API
  slug: open-instabase-secrets-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/instabase/overview
- group: other
  href: https://artifacts.apis.io/instabase/overlays/instabase-aihub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instabase-aihub-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instabase/privacy/instabase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instabase-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/instabase/deprecation/instabase-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/instabase-deprecation-policy.yml
- group: company
  title: ''
  type: Website
  url: https://www.instabase.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.instabase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.instabase.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.instabase.com/api-sdk/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.instabase.com/overview/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.instabase.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.instabase.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instabase
- group: start
  title: ''
  type: SignUp
  url: https://aihub.instabase.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instabase.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.instabase.com/
- group: build
  href: https://artifacts.apis.io/instabase/packages/instabase-packages.yml
  title: ''
  type: SDKs
  url: packages/instabase-packages.yml
- group: build
  href: https://artifacts.apis.io/instabase/packages/instabase-packages.yml
  title: ''
  type: Packages
  url: packages/instabase-packages.yml
- group: agent
  href: https://artifacts.apis.io/instabase/mcp/instabase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instabase-mcp.yml
- group: agent
  href: https://artifacts.apis.io/instabase/llms/instabase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instabase-llms.txt
- group: agent
  href: https://artifacts.apis.io/instabase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/instabase/conventions/instabase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instabase-conventions.yml
- group: operate
  href: https://artifacts.apis.io/instabase/changelog/instabase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/instabase-changelog.yml
- group: design
  href: https://artifacts.apis.io/instabase/lifecycle/instabase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instabase-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.instabase.com/policies/upgrades.md
- group: design
  href: https://artifacts.apis.io/instabase/conformance/instabase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instabase-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.instabase.com/
- group: design
  href: https://artifacts.apis.io/instabase/asyncapi/instabase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/instabase-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/instabase/well-known/instabase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instabase-well-known.yml
- group: auth
  href: https://artifacts.apis.io/instabase/authentication/instabase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instabase-authentication.yml
- group: agent
  href: https://artifacts.apis.io/instabase/agentic-access/instabase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instabase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/instabase/security/instabase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instabase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instabase/security/instabase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/instabase-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.instabase.com/
created: '2026-07-17'
description: Instabase is an agentic automation platform that transforms complex, document-heavy workflows using AI. Its AI Hub product uses large language models and packet-aware AI agents to extract, classify, validate, and reason over unstructured document packets (PDFs, images, spreadsheets, emails, scans, and more), turning them into structured, verifiable intelligence. AI Hub exposes a REST API and Python SDK for creating file batches, running automation apps and production deployments, reading and writing workspace files, and managing secrets, with industry solutions for financial services, insurance, healthcare, and the public sector. Instabase is venture-backed (a16z, Greylock, Index Ventures).
image: https://cdn.prod.website-files.com/6883b569dca0edf626a1fce5/68cdbf2b866f068b4585e5ea_Open%20graph.png
layout: provider
mcp_servers:
- description: 'Official Instabase AI Hub documentation MCP server. The AI Hub docs site advertises an MCP endpoint for AI client integration (Claude Code, Cursor, etc.) that exposes the documentation corpus. Probed '
  name: Instabase MCP Server
  slug: instabase-aihub-docs
modified: '2026-07-19'
name: Instabase
nav: Providers
network: true
overview: 'Instabase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audit API, Batches API, Files API, and 3 more. Tagged areas include Company, Intelligent Document Processing, Document AI, Artificial Intelligence, and Machine Learning.


  The Instabase catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Instabase''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 26 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Instabase API Rules
  rule_count: 68
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 6
  slug: instabase-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 16.6
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.52
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 64.5
    developer_ergonomics: 65.7
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instabase/instabase-2026-07-25T222558.png
security:
- kind: authentication
  name: Instabase Authentication
  slug: instabase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Instabase Domain Security
  slug: instabase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Instabase Vulnerability Disclosure
  slug: instabase-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Instabase Trust Center
  slug: instabase-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: Manage AI Hub secrets
  slug: instabase-manage-secrets
  url: https://artifacts.apis.io/instabase/skills/instabase-manage-secrets.md
- name: Process documents with an AI Hub app
  slug: instabase-process-documents
  url: https://artifacts.apis.io/instabase/skills/instabase-process-documents.md
- name: Run a production app deployment
  slug: instabase-run-deployment
  url: https://artifacts.apis.io/instabase/skills/instabase-run-deployment.md
slug: instabase
tags:
- Company
- Intelligent Document Processing
- Document AI
- Artificial Intelligence
- Machine Learning
- Automation
- Data Extraction
- LLM
- Financial Services
- Insurance
website: https://www.instabase.com/
---
