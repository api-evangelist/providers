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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: IBM Quantum Agentic Access
  operation_count: 30
  slug: ibm-quantum-agentic-access
  summary_line: 30 operations · 8 acting
api_count: 1
apis:
- description: 'Premium / Flex-tier service for discovering and invoking abstracted Qiskit Functions — pre-packaged quantum-classical workflows (e.g. circuit cutting, error-mitigation pipelines) callable through the '
  name: Qiskit Functions Catalog API
  slug: qiskit-functions-catalog-api
- description: Cloud-hosted, AI-augmented transpilation of OpenQASM 3 circuits down to IBM Quantum native gates and backend topology. Bundled with Flex and Premium plans.
  name: Qiskit Transpiler as a Service API
  slug: qiskit-transpiler-as-a-service-api
- baseURL: /api
  baseurl_source: spec
  description: The Accounts API from ibm-quantum — 1 operation(s) for accounts.
  name: ibm-quantum Accounts API
  phrasing_intents:
  - id: get_account
    intent: Get an account's configuration
    question: What is the current configuration of my account?
  phrasing_ops: 1
  slug: ibm-quantum-accounts-api
- baseURL: /api
  baseurl_source: spec
  description: The Analytics API from ibm-quantum — 4 operation(s) for analytics.
  name: ibm-quantum Analytics API
  phrasing_intents:
  - id: analytics_usage
    intent: Get quantum usage analytics
    question: How much quantum compute time have I used this month?
  - id: get_usage_analytics_grouped
    intent: Group quantum usage by a dimension
    question: How is my usage split by backend?
  - id: get_usage_analytics_grouped_by_date
    intent: Group quantum usage by date
    question: How much did I use each day?
  - id: analytics_filters
    intent: List analytics filters
    question: Which filters can I use to slice quantum usage?
  phrasing_ops: 4
  slug: ibm-quantum-analytics-api
- baseURL: /api
  baseurl_source: spec
  description: The Backends API from ibm-quantum — 5 operation(s) for backends.
  name: ibm-quantum Backends API
  phrasing_intents:
  - id: list_backends
    intent: List my quantum backends
    question: Which quantum backends can my account access?
  - id: get_backend_properties
    intent: Get a backend's properties
    question: What are the properties of a specific backend?
  - id: get_backend_configuration
    intent: Get a backend's configuration
    question: What configuration does a backend have?
  - id: get_backend_status
    intent: Get a backend's status
    question: Is a particular backend online and available?
  - id: get_backend_defaults
    intent: Get a backend's default settings
    question: What are the default settings for a backend?
  phrasing_ops: 5
  slug: ibm-quantum-backends-api
- baseURL: /api
  baseurl_source: spec
  description: The Instances API from ibm-quantum — 3 operation(s) for instances.
  name: ibm-quantum Instances API
  phrasing_intents:
  - id: get_instance
    intent: Get my current Qiskit Runtime instance
    question: Which Qiskit Runtime instance am I currently logged in to?
  - id: get_instance_configuration
    intent: Get configuration of my Qiskit Runtime instance
    question: What is the instance limit in seconds for my Qiskit Runtime instance?
  - id: replace_instance_configuration
    intent: Update the current instance configuration
    question: How do I change the instance limit on my current instance?
  - id: get_usage
    intent: Check my instance's usage
    question: How much of my Qiskit Runtime instance have I used?
  phrasing_ops: 4
  slug: ibm-quantum-instances-api
- baseURL: /api
  baseurl_source: spec
  description: The Jobs API from ibm-quantum — 7 operation(s) for jobs.
  name: ibm-quantum Jobs API
  phrasing_intents:
  - id: get_job
    intent: Get a quantum job's details
    question: What are the details of a quantum program job I ran?
  - id: delete_job
    intent: Delete a finished quantum job
    question: How do I delete a quantum job and its data?
  - id: list_jobs
    intent: List my quantum program jobs
    question: Which quantum jobs have I run?
  - id: create_job
    intent: Run a quantum program job
    question: How do I run a quantum program on a backend?
  - id: get_job_results_jid
    intent: Get the results of a quantum job
    question: Where do I get the final result of a quantum job?
  - id: get_jog_logs_jid
    intent: List logs for a quantum job
    question: Can I see the logs a quantum job produced?
  - id: cancel_job_jid
    intent: Cancel a quantum job
    question: How do I cancel a quantum job that is still running?
  - id: get_job_metrics_jid
    intent: Get metrics for a quantum job
    question: What metrics were collected for a quantum job?
  phrasing_ops: 9
  slug: ibm-quantum-jobs-api
- baseURL: /api
  baseurl_source: spec
  description: The Sessions API from ibm-quantum — 3 operation(s) for sessions.
  name: ibm-quantum Sessions API
  phrasing_intents:
  - id: create_session
    intent: Open a new runtime session
    question: How do I open a new Qiskit Runtime session?
  - id: get_session
    intent: Get a runtime session
    question: What is the status of a Qiskit Runtime session?
  - id: update_session
    intent: Accept or reject new jobs in a session
    question: How do I stop a session from accepting new jobs?
  - id: delete_session_close
    intent: Close a runtime session
    question: How do I close a Qiskit Runtime session so no more jobs run?
  phrasing_ops: 4
  slug: ibm-quantum-sessions-api
- baseURL: /api
  baseurl_source: spec
  description: The Tags API from ibm-quantum — 1 operation(s) for tags.
  name: ibm-quantum Tags API
  phrasing_intents:
  - id: list_tags
    intent: Search job tags
    question: How do I find the tags applied to my Qiskit Runtime jobs?
  phrasing_ops: 1
  slug: ibm-quantum-tags-api
- baseURL: /api
  baseurl_source: spec
  description: The Versions API from ibm-quantum — 1 operation(s) for versions.
  name: ibm-quantum Versions API
  phrasing_intents:
  - id: get_versions
    intent: List available API versions
    question: Which versions of the Qiskit Runtime API are available?
  phrasing_ops: 1
  slug: ibm-quantum-versions-api
- baseURL: /api
  baseurl_source: spec
  description: The Workloads API from ibm-quantum — 1 operation(s) for workloads.
  name: ibm-quantum Workloads API
  phrasing_intents:
  - id: find_instance_workloads
    intent: List my instance workloads
    question: Which jobs, sessions or batches have I run on my instance?
  phrasing_ops: 1
  slug: ibm-quantum-workloads-api
arazzos:
- description: List recent job-mode workloads from analytics, then pull the full job record and metrics for the most recent one.
  name: IBM Quantum Audit Workloads and Drill Into Job
  slug: ibm-quantum-audit-workloads-and-drill-into-job-workflow
- description: Verify a backend is online, then gather its calibration properties and pulse defaults for circuit transpilation.
  name: IBM Quantum Backend Readiness Preflight
  slug: ibm-quantum-backend-readiness-preflight-workflow
- description: Check a job's status and cancel it only if it is still queued or running.
  name: IBM Quantum Cancel Running Job
  slug: ibm-quantum-cancel-running-job-workflow
- description: Poll a job to completion, then retrieve both its result payload and its execution logs.
  name: IBM Quantum Job Results and Logs
  slug: ibm-quantum-job-results-and-logs-workflow
- description: List recent jobs, then pull the full details and execution metrics for the most recent one.
  name: IBM Quantum List Jobs and Inspect
  slug: ibm-quantum-list-jobs-and-inspect-workflow
- description: Discover the live API version, then list accessible backends and check one backend's status using that version.
  name: IBM Quantum Negotiate Version and List Backends
  slug: ibm-quantum-negotiate-version-and-list-backends-workflow
- description: Read a session's state, toggle whether it accepts new jobs, and confirm the change.
  name: IBM Quantum Pause Session and Confirm
  slug: ibm-quantum-pause-session-and-confirm-workflow
- description: List accessible backends, inspect a chosen backend's configuration, and submit a job to it.
  name: IBM Quantum Select Backend and Submit Job
  slug: ibm-quantum-select-backend-and-submit-job-workflow
- description: Open a Qiskit Runtime session, run a job inside it, then close the session.
  name: IBM Quantum Session Run and Close
  slug: ibm-quantum-session-run-and-close-workflow
- description: Submit a Qiskit Runtime primitive job, poll until it reaches a terminal state, and fetch the final result.
  name: IBM Quantum Submit Job and Poll Results
  slug: ibm-quantum-submit-job-and-poll-results-workflow
- description: Replace a job's tags, confirm the change on the job, and search the tag catalog for one of them.
  name: IBM Quantum Tag Job and Verify
  slug: ibm-quantum-tag-job-and-verify-workflow
- description: Check instance usage and remaining limit before submitting a job, skipping submission when the limit is reached.
  name: IBM Quantum Usage-Aware Job Submission
  slug: ibm-quantum-usage-aware-job-submission-workflow
artifact_total: 84
collections:
- collection_type: postman
  name: Qiskit Runtime Analytics API
  slug: postman-ibm-quantum-runtime-analytics
- collection_type: postman
  name: Qiskit Runtime Backends API
  slug: postman-ibm-quantum-runtime-backends
- collection_type: postman
  name: Qiskit Runtime Instances API
  slug: postman-ibm-quantum-runtime-instances
- collection_type: postman
  name: Qiskit Runtime Jobs API
  slug: postman-ibm-quantum-runtime-jobs
- collection_type: postman
  name: Qiskit Runtime Sessions API
  slug: postman-ibm-quantum-runtime-sessions
- collection_type: postman
  name: Qiskit Runtime Versions API
  slug: postman-ibm-quantum-runtime-versions
- collection_type: open
  name: Qiskit Runtime Analytics Accounts API
  slug: open-ibm-quantum-accounts-api
- collection_type: open
  name: Qiskit Runtime Accounts Analytics API
  slug: open-ibm-quantum-analytics-api
- collection_type: open
  name: Qiskit Runtime Analytics Accounts Backends API
  slug: open-ibm-quantum-backends-api
- collection_type: open
  name: Qiskit Runtime Analytics Accounts Instances API
  slug: open-ibm-quantum-instances-api
- collection_type: open
  name: Qiskit Runtime Analytics Accounts Jobs API
  slug: open-ibm-quantum-jobs-api
- collection_type: open
  name: Qiskit Runtime Analytics API
  slug: open-ibm-quantum-runtime-analytics
- collection_type: open
  name: Qiskit Runtime Backends API
  slug: open-ibm-quantum-runtime-backends
- collection_type: open
  name: Qiskit Runtime Instances API
  slug: open-ibm-quantum-runtime-instances
- collection_type: open
  name: Qiskit Runtime Jobs API
  slug: open-ibm-quantum-runtime-jobs
- collection_type: open
  name: Qiskit Runtime Sessions API
  slug: open-ibm-quantum-runtime-sessions
- collection_type: open
  name: Qiskit Runtime Versions API
  slug: open-ibm-quantum-runtime-versions
- collection_type: open
  name: Qiskit Runtime Analytics Accounts Sessions API
  slug: open-ibm-quantum-sessions-api
- collection_type: open
  name: Qiskit Runtime Analytics Accounts Tags API
  slug: open-ibm-quantum-tags-api
- collection_type: open
  name: Qiskit Runtime Analytics Accounts Versions API
  slug: open-ibm-quantum-versions-api
- collection_type: open
  name: Qiskit Runtime Analytics Accounts Workloads API
  slug: open-ibm-quantum-workloads-api
common:
- group: design
  href: https://artifacts.apis.io/ibm-quantum/rules/ibm-quantum-rules.yml
  title: ''
  type: Spectral
  url: rules/ibm-quantum-rules.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/rules/ibm-quantum-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ibm-quantum-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/ibm-quantum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/data-model/ibm-quantum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ibm-quantum-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ibm-quantum/changelog/ibm-quantum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ibm-quantum-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ibm-quantum/security/ibm-quantum-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ibm-quantum-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/errors/ibm-quantum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ibm-quantum-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/conformance/ibm-quantum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ibm-quantum-conformance.yml
- group: other
  href: https://artifacts.apis.io/ibm-quantum/overlays/ibm-quantum-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ibm-quantum-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ibm-quantum/llms/ibm-quantum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ibm-quantum-llms.txt
- group: auth
  href: https://artifacts.apis.io/ibm-quantum/well-known/ibm-quantum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ibm-quantum-security.txt
- group: agent
  href: https://artifacts.apis.io/ibm-quantum/well-known/ibm-quantum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibm-quantum-well-known.yml
- group: other
  href: https://artifacts.apis.io/ibm-quantum/hosts/ibm-quantum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ibm-quantum-hosts.yml
- group: build
  href: https://artifacts.apis.io/ibm-quantum/integrations/ibm-quantum-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ibm-quantum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ibm-quantum/vendors/ibm-quantum-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ibm-quantum-vendors.yml
- group: build
  href: https://artifacts.apis.io/ibm-quantum/packages/ibm-quantum-packages.yml
  title: ''
  type: Packages
  url: packages/ibm-quantum-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.ibm.com/account/reg/us-en/signup?formid=urx-52753&cm_sp=ibmdev-_-developer-_-trial
- group: docs
  title: ''
  type: APIReference
  url: https://quantum.cloud.ibm.com/docs/en/api/qiskit-runtime-rest
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/
- group: agent
  href: https://artifacts.apis.io/ibm-quantum/agentic-access/ibm-quantum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibm-quantum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ibm-quantum/security/ibm-quantum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ibm-quantum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ibm-quantum/security/ibm-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibm-quantum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ibm-quantum/authentication/ibm-quantum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ibm-quantum-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ibm-quantum/overview
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-audit-workloads-and-drill-into-job-workflow.yml
  title: IBM Quantum Audit Workloads and Drill Into Job
  type: Arazzo
  url: arazzo/ibm-quantum-audit-workloads-and-drill-into-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-backend-readiness-preflight-workflow.yml
  title: IBM Quantum Backend Readiness Preflight
  type: Arazzo
  url: arazzo/ibm-quantum-backend-readiness-preflight-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-cancel-running-job-workflow.yml
  title: IBM Quantum Cancel Running Job
  type: Arazzo
  url: arazzo/ibm-quantum-cancel-running-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-job-results-and-logs-workflow.yml
  title: IBM Quantum Job Results and Logs
  type: Arazzo
  url: arazzo/ibm-quantum-job-results-and-logs-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-list-jobs-and-inspect-workflow.yml
  title: IBM Quantum List Jobs and Inspect
  type: Arazzo
  url: arazzo/ibm-quantum-list-jobs-and-inspect-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-negotiate-version-and-list-backends-workflow.yml
  title: IBM Quantum Negotiate Version and List Backends
  type: Arazzo
  url: arazzo/ibm-quantum-negotiate-version-and-list-backends-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-pause-session-and-confirm-workflow.yml
  title: IBM Quantum Pause Session and Confirm
  type: Arazzo
  url: arazzo/ibm-quantum-pause-session-and-confirm-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-select-backend-and-submit-job-workflow.yml
  title: IBM Quantum Select Backend and Submit Job
  type: Arazzo
  url: arazzo/ibm-quantum-select-backend-and-submit-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-session-run-and-close-workflow.yml
  title: IBM Quantum Session Run and Close
  type: Arazzo
  url: arazzo/ibm-quantum-session-run-and-close-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-submit-job-and-poll-results-workflow.yml
  title: IBM Quantum Submit Job and Poll Results
  type: Arazzo
  url: arazzo/ibm-quantum-submit-job-and-poll-results-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-tag-job-and-verify-workflow.yml
  title: IBM Quantum Tag Job and Verify
  type: Arazzo
  url: arazzo/ibm-quantum-tag-job-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/arazzo/ibm-quantum-usage-aware-job-submission-workflow.yml
  title: IBM Quantum Usage-Aware Job Submission
  type: Arazzo
  url: arazzo/ibm-quantum-usage-aware-job-submission-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.ibm.com/quantum
- group: start
  title: ''
  type: Portal
  url: https://quantum.cloud.ibm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://quantum.cloud.ibm.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://quantum.cloud.ibm.com/docs/api/qiskit-runtime-rest
- group: docs
  title: Qiskit Runtime OpenAPI specification
  type: OpenAPI
  url: https://quantum.cloud.ibm.com/api/openapi.json
- group: commercial
  title: Plans overview
  type: Pricing
  url: https://quantum.cloud.ibm.com/docs/en/guides/plans-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/quantum/pricing
- group: start
  title: Get Started
  type: GettingStarted
  url: https://docs.quantum.ibm.com/start
- group: start
  title: IBM Quantum Composer
  type: Sandbox
  url: https://quantum.cloud.ibm.com/composer
- group: learn
  title: IBM Quantum Learning
  type: Training
  url: https://quantum.cloud.ibm.com/learning
- group: operate
  title: IBM Quantum Network
  type: Community
  url: https://www.ibm.com/quantum/network
- group: company
  title: ''
  type: Blog
  url: https://www.ibm.com/quantum/blog
- group: other
  title: ''
  type: Research
  url: https://research.ibm.com/quantum-computing
- group: operate
  title: ''
  type: StatusPage
  url: https://cloud.ibm.com/status
- group: start
  title: ''
  type: Signup
  url: https://cloud.ibm.com/registration
- group: auth
  title: IBM Cloud IAM
  type: Authentication
  url: https://www.ibm.com/cloud/iam
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ibm.com/trust
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Qiskit
- group: build
  title: Qiskit Community GitHub
  type: GitHubOrganization
  url: https://github.com/qiskit-community
- group: build
  title: Qiskit SDK (Python + Rust)
  type: SDKs
  url: https://github.com/Qiskit/qiskit
- group: build
  title: qiskit-ibm-runtime — Python client
  type: SDKs
  url: https://github.com/Qiskit/qiskit-ibm-runtime
- group: build
  title: qiskit-ibm-runtime-c — C / Rust client
  type: SDKs
  url: https://github.com/Qiskit/qiskit-ibm-runtime-c
- group: build
  title: qiskit-ibm-catalog — Qiskit Functions client
  type: SDKs
  url: https://github.com/Qiskit/qiskit-ibm-catalog
- group: build
  title: Qiskit Aer — high-performance simulator
  type: SDKs
  url: https://github.com/Qiskit/qiskit-aer
- group: build
  title: Qiskit Serverless
  type: Tools
  url: https://github.com/Qiskit/qiskit-serverless
- group: build
  title: Qiskit Fermions
  type: Tools
  url: https://github.com/Qiskit/qiskit-fermions
- group: build
  title: Qiskit Ecosystem registry
  type: CodeExamples
  url: https://github.com/Qiskit/ecosystem
- group: docs
  title: Qiskit Documentation source
  type: Documentation
  url: https://github.com/Qiskit/documentation
- group: build
  title: qiskit on PyPI
  type: Package
  url: https://pypi.org/project/qiskit/
- group: build
  title: qiskit-ibm-runtime on PyPI
  type: Package
  url: https://pypi.org/project/qiskit-ibm-runtime/
- group: operate
  title: Qiskit Slack
  type: Forums
  url: https://qisk.it/join-slack
- group: operate
  title: Qiskit on Stack Overflow
  type: Forums
  url: https://stackoverflow.com/questions/tagged/qiskit
- group: commercial
  href: https://artifacts.apis.io/ibm-quantum/plans/ibm-quantum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ibm-quantum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ibm-quantum/rate-limits/ibm-quantum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ibm-quantum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ibm-quantum/finops/ibm-quantum-finops.yml
  title: ''
  type: FinOps
  url: finops/ibm-quantum-finops.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/rules/ibm-quantum-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/ibm-quantum-rules.yml
- group: design
  href: https://artifacts.apis.io/ibm-quantum/vocabulary/ibm-quantum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ibm-quantum-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/ibm-quantum/compliance/ibm-quantum-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ibm-quantum-compliance.yml
created: '2026-05-25'
description: IBM Quantum is IBM's quantum computing program — the operator of the IBM Quantum Platform (quantum.cloud.ibm.com), the publisher of the open-source Qiskit SDK, and the provider of the Qiskit Runtime REST API for submitting Sampler and Estimator primitive jobs to 100+ qubit Heron-generation QPUs and managed simulators. The platform combines an Apache-2.0 software stack (Qiskit, qiskit-ibm-runtime, qiskit-ibm-catalog, Qiskit Aer, Qiskit Serverless, Qiskit Functions) with a tiered access model (Open / Pay-As-You-Go / Flex / Premium / On-Premises) and is the longest-running commercial quantum computing API surface in the industry.
examples:
- key_count: 2
  name: IBM Quantum Create Sampler Job Example
  slug: ibm-quantum-create-sampler-job-example
- key_count: 2
  name: IBM Quantum Create Session Example
  slug: ibm-quantum-create-session-example
- key_count: 2
  name: IBM Quantum List Backends Example
  slug: ibm-quantum-list-backends-example
features:
- 100+ qubit IBM Quantum processing units (Heron r2 generation) accessible via Qiskit Runtime
- Sampler primitive — circuit sampling for distribution-level results
- Estimator primitive — expectation value evaluation for observables
- Sessions for grouping primitive jobs with priority backend access
- Error suppression and mitigation (dynamical decoupling, ZNE, PEC, readout mitigation, noise-aware compilation)
- Qiskit SDK 2.x — open-source Python + Rust + C quantum circuit framework
- qiskit-ibm-runtime Python client for the REST API
- Qiskit C API for low-level integration in C/Rust applications
- Qiskit Functions — pre-packaged quantum-classical workflows on Flex and Premium
- Qiskit Transpiler as a Service — AI-augmented cloud transpilation
- Qiskit Serverless — distributed quantum + classical execution
- Qiskit Aer — high-performance noisy simulator
- IBM Quantum Composer — drag-and-drop circuit builder
- OpenQASM 2 and OpenQASM 3 program input
- Date-based API versioning via the IBM-API-Version header
- Global and EU-DE regional endpoints
- IBM Cloud IAM bearer authentication, Service-CRN per instance
- Five access plans — Open (free), Pay-As-You-Go, Flex, Premium, On-Premises
- 10 free minutes / 28-day rolling window on Open Plan, with an opt-in 180-minute / 12-month bonus
- Analytics endpoints for FinOps reporting per instance
- Apache 2.0 license across Qiskit core, qiskit-ibm-runtime, qiskit-ibm-catalog, ecosystem repos
- Active ecosystem registry of community Qiskit-compatible projects
finops:
- has_sources: true
  method: derived
  name: IBM Quantum Finops
  primary_unit: ''
  service_category: ''
  slug: ibm-quantum-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ibm-quantum.png
json_schemas:
- name: IBM Quantum Backend
  property_count: 18
  slug: ibm-quantum-backend
- name: IBM Quantum Runtime Job
  property_count: 0
  slug: ibm-quantum-job
- name: IBM Quantum Runtime Session
  property_count: 13
  slug: ibm-quantum-session
jsonld:
- class_count: 0
  name: Ibm Quantum Context
  property_count: 8
  slug: ibm-quantum-context
layout: provider
modified: '2026-09-16'
name: IBM Quantum
nav: Providers
network: true
overview: 'IBM Quantum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including ibm-quantum Accounts API, ibm-quantum Analytics API, ibm-quantum Backends API, and 8 more. Tagged areas include Quantum Computing, Analytics, and Job.


  The IBM Quantum catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  IBM Quantum''s developer surface includes changelog, signup flow, API reference, authentication, developer portal, documentation, pricing, and 69 more developer resources.'
plans:
- name: IBM Quantum Plans Pricing
  plan_count: 5
  slug: ibm-quantum-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: IBM Quantum Rate Limits
  slug: ibm-quantum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: IBM Quantum — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: ibm-quantum-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: IBM Quantum API Rules
  rule_count: 4
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 5
  slug: ibm-quantum-rules
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.6
  coverage:
    artifact_dirs: 41
    catalog_earned: 62.0
    catalog_earned_first_party: 12.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 68.8
    developer_ergonomics: 82.0
    discoverability: 66.1
    operational_transparency: 42.9
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibm-quantum/ibm-quantum-2026-06-20T183130.png
security:
- kind: authentication
  name: IBM Quantum Authentication
  slug: ibm-quantum-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: IBM Quantum Domain Security
  slug: ibm-quantum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IBM Quantum Vulnerability Disclosure
  slug: ibm-quantum-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: ibm-quantum-create-session-workflow
  slug: ibm-quantum-create-session-workflow
  url: https://artifacts.apis.io/ibm-quantum/skills/ibm-quantum-create-session-workflow.md
- name: ibm-quantum-run-job-get-results
  slug: ibm-quantum-run-job-get-results
  url: https://artifacts.apis.io/ibm-quantum/skills/ibm-quantum-run-job-get-results.md
slug: ibm-quantum
tags:
- Quantum Computing
- Analytics
- Job
website: https://www.ibm.com/
---
