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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Dataiku Agentic Access
  operation_count: 88
  slug: dataiku-agentic-access
  summary_line: 88 operations · 36 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Python client library for interacting with Dataiku DSS.
  name: Dataiku Python API
  slug: dataiku-python-api
- description: Internal API for use within recipes, notebooks, and plugins in Dataiku DSS.
  name: Dataiku Internal API
  slug: dataiku-internal-api
- description: R client library for interacting with Dataiku DSS.
  name: Dataiku R API
  slug: dataiku-r-api
- description: JavaScript API for building custom web applications that read from Dataiku datasets within DSS.
  name: Dataiku JavaScript API
  slug: dataiku-javascript-api
- description: Scala API for reading and writing DSS datasets from the Spark and Scala environment within Dataiku DSS.
  name: Dataiku Scala API
  slug: dataiku-scala-api
- description: API for developing custom plugins that extend Dataiku DSS with custom datasets, recipes, processors, and web applications.
  name: Dataiku Plugin API
  slug: dataiku-plugin-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage sign-off workflows on artifacts
  name: Dataiku Artifact Sign-Offs API
  slug: dataiku-artifact-sign-offs-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage governed artifacts (models, projects, etc.)
  name: Dataiku Artifacts API
  slug: dataiku-artifacts-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage API keys for service access
  name: Dataiku Authentication API
  slug: dataiku-authentication-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage blueprint version definitions
  name: Dataiku Blueprint Versions API
  slug: dataiku-blueprint-versions-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage governance blueprints that define artifact types
  name: Dataiku Blueprints API
  slug: dataiku-blueprints-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Import and export project bundles
  name: Dataiku Bundles API
  slug: dataiku-bundles-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage code environments for Python and R
  name: Dataiku Code Envs API
  slug: dataiku-code-envs-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage data connections
  name: Dataiku Connections API
  slug: dataiku-connections-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage custom fields on artifacts
  name: Dataiku Custom Fields API
  slug: dataiku-custom-fields-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage datasets within projects
  name: Dataiku Datasets API
  slug: dataiku-datasets-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage instance-level settings
  name: Dataiku General Settings API
  slug: dataiku-general-settings-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage service generations (versions)
  name: Dataiku Generations API
  slug: dataiku-generations-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage global API keys
  name: Dataiku Global API Keys API
  slug: dataiku-global-api-keys-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage DSS groups
  name: Dataiku Groups API
  slug: dataiku-groups-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Run and monitor build jobs
  name: Dataiku Jobs API
  slug: dataiku-jobs-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage folders for unstructured data
  name: Dataiku Managed Folders API
  slug: dataiku-managed-folders-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage user-defined meanings
  name: Dataiku Meanings API
  slug: dataiku-meanings-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Retrieve metrics and health information
  name: Dataiku Metrics API
  slug: dataiku-metrics-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage model evaluation stores
  name: Dataiku Model Evaluation Stores API
  slug: dataiku-model-evaluation-stores-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage DSS plugins
  name: Dataiku Plugins API
  slug: dataiku-plugins-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage DSS projects
  name: Dataiku Projects API
  slug: dataiku-projects-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage recipes and data transformations
  name: Dataiku Recipes API
  slug: dataiku-recipes-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage governance roles and assignments
  name: Dataiku Roles API
  slug: dataiku-roles-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage trained machine learning models
  name: Dataiku Saved Models API
  slug: dataiku-saved-models-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage and trigger automation scenarios
  name: Dataiku Scenarios API
  slug: dataiku-scenarios-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: The Services API from Dataiku — 4 operation(s) for services.
  name: Dataiku Services API
  slug: dataiku-services-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Execute SQL queries on connections
  name: Dataiku SQL Queries API
  slug: dataiku-sql-queries-api
- baseURL: https://dss.example.com/public/api
  baseurl_source: declared
  description: Manage Govern users
  name: Dataiku Users API
  slug: dataiku-users-api
arazzos:
- description: List a project's recipes, read one recipe's inputs and outputs, and list the project's jobs.
  name: Dataiku Audit Recipe and Project Jobs
  slug: dataiku-audit-recipe-and-jobs-workflow
- description: Create a DSS project, add a managed dataset to it, and confirm the dataset definition.
  name: Dataiku Bootstrap Project with First Dataset
  slug: dataiku-bootstrap-project-workflow
- description: List a project's managed folders and read the file contents of one folder.
  name: Dataiku Browse Managed Folder Contents
  slug: dataiku-browse-managed-folder-workflow
- description: Start a build job for a dataset output and poll the job until it reaches a terminal state.
  name: Dataiku Build Dataset and Poll Job
  slug: dataiku-build-dataset-job-workflow
- description: Create a dataset, apply an explicit schema to it, and kick off a build job.
  name: Dataiku Create Dataset, Set Schema, and Build
  slug: dataiku-create-dataset-set-schema-build-workflow
- description: Create a governed artifact under a blueprint, set its custom field values, and read them back.
  name: Dataiku Create Govern Artifact with Custom Fields
  slug: dataiku-create-govern-artifact-workflow
- description: Create a governance blueprint, add a first version to it, and read the version back.
  name: Dataiku Create Govern Blueprint and Version
  slug: dataiku-create-govern-blueprint-version-workflow
- description: Verify a project, create an export bundle for it, and list bundles to confirm the export.
  name: Dataiku Export Project Bundle
  slug: dataiku-export-project-bundle-workflow
- description: Import a generation bundle for a service, preload it into memory, then switch the service to it.
  name: Dataiku Import and Preload API Node Generation
  slug: dataiku-import-and-preload-generation-workflow
- description: List a project's datasets, fetch a dataset definition, and read a sample of its rows.
  name: Dataiku Inspect and Read a Dataset
  slug: dataiku-inspect-and-read-dataset-workflow
- description: List a project's saved models and fetch the details of one model including its active version.
  name: Dataiku Inspect Saved Model
  slug: dataiku-inspect-saved-model-workflow
- description: Verify a deployed service, list its generations, switch the active generation, and enable the service.
  name: Dataiku Promote API Node Generation
  slug: dataiku-promote-apinode-generation-workflow
- description: Create a DSS user, confirm it by reading the user back, and assign groups via update.
  name: Dataiku Provision DSS User
  slug: dataiku-provision-user-workflow
- description: List an artifact's sign-off steps, read one step, and add an approve or reject review to it.
  name: Dataiku Review Artifact Sign-Off
  slug: dataiku-review-artifact-signoff-workflow
- description: Trigger a scenario run and poll its lightweight status until it is no longer running.
  name: Dataiku Run Scenario and Poll to Completion
  slug: dataiku-run-scenario-and-poll-workflow
- description: Verify a DSS connection exists, then execute a SQL query against it and return the rows.
  name: Dataiku Resolve Connection and Run SQL Query
  slug: dataiku-run-sql-query-workflow
- description: Read a project's current metadata, then write an updated label, description, and tags.
  name: Dataiku Tag Project Metadata
  slug: dataiku-tag-project-metadata-workflow
- description: Verify a project, delete a dataset within it, then delete the project itself.
  name: Dataiku Teardown Project
  slug: dataiku-teardown-project-workflow
artifact_total: 218
collections:
- collection_type: postman
  name: Dataiku API Node Administration API
  slug: postman-dataiku-api-node-admin
- collection_type: postman
  name: Dataiku Govern API
  slug: postman-dataiku-govern-api
- collection_type: postman
  name: Dataiku DSS Public API
  slug: postman-dataiku-public-api
- collection_type: open
  name: Dataiku API Node Administration API
  slug: open-dataiku-api-node-admin
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs API
  slug: open-dataiku-artifact-sign-offs-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Artifacts API
  slug: open-dataiku-artifacts-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Authentication API
  slug: open-dataiku-authentication-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Blueprint Versions API
  slug: open-dataiku-blueprint-versions-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Blueprints API
  slug: open-dataiku-blueprints-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Bundles API
  slug: open-dataiku-bundles-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Code Envs API
  slug: open-dataiku-code-envs-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Connections API
  slug: open-dataiku-connections-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Custom Fields API
  slug: open-dataiku-custom-fields-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Datasets API
  slug: open-dataiku-datasets-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs General Settings API
  slug: open-dataiku-general-settings-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Generations API
  slug: open-dataiku-generations-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Global API Keys API
  slug: open-dataiku-global-api-keys-api
- collection_type: open
  name: Dataiku Govern API
  slug: open-dataiku-govern-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Groups API
  slug: open-dataiku-groups-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Jobs API
  slug: open-dataiku-jobs-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Managed Folders API
  slug: open-dataiku-managed-folders-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Meanings API
  slug: open-dataiku-meanings-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Metrics API
  slug: open-dataiku-metrics-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Model Evaluation Stores API
  slug: open-dataiku-model-evaluation-stores-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Plugins API
  slug: open-dataiku-plugins-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Projects API
  slug: open-dataiku-projects-api
- collection_type: open
  name: Dataiku DSS Public API
  slug: open-dataiku-public-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Recipes API
  slug: open-dataiku-recipes-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Roles API
  slug: open-dataiku-roles-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Saved Models API
  slug: open-dataiku-saved-models-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Scenarios API
  slug: open-dataiku-scenarios-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Services API
  slug: open-dataiku-services-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs SQL Queries API
  slug: open-dataiku-sql-queries-api
- collection_type: open
  name: Dataiku API Node Administration Artifact Sign-Offs Users API
  slug: open-dataiku-users-api
common:
- group: other
  href: https://artifacts.apis.io/dataiku/capabilities/dataiku-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dataiku-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dataiku.com/legal/dataiku-cloud/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/dataiku/finops/dataiku-finops.yml
  title: ''
  type: FinOps
  url: finops/dataiku-finops.yml
- group: operate
  href: https://artifacts.apis.io/dataiku/rate-limits/dataiku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dataiku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dataiku/plans/dataiku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dataiku-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dataiku/rules/dataiku-rules.yml
  title: ''
  type: Spectral
  url: rules/dataiku-rules.yml
- group: design
  href: https://artifacts.apis.io/dataiku/rules/dataiku-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/dataiku-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/dataiku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dataiku/data-model/dataiku-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dataiku-data-model.yml
- group: design
  href: https://artifacts.apis.io/dataiku/errors/dataiku-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dataiku-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dataiku/conformance/dataiku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataiku-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dataiku/llms/dataiku-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataiku-llms.txt
- group: auth
  href: https://artifacts.apis.io/dataiku/well-known/dataiku-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dataiku-security.txt
- group: agent
  href: https://artifacts.apis.io/dataiku/well-known/dataiku-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dataiku-well-known.yml
- group: other
  href: https://artifacts.apis.io/dataiku/hosts/dataiku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataiku-hosts.yml
- group: other
  href: https://artifacts.apis.io/dataiku/vendors/dataiku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataiku-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.dataiku.com/legal/trust
- group: company
  title: ''
  type: Newsroom
  url: https://www.dataiku.com/company/news
- group: company
  title: ''
  type: Website
  url: https://www.dataiku.com/
- group: agent
  href: https://artifacts.apis.io/dataiku/agentic-access/dataiku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dataiku-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dataiku/security/dataiku-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dataiku-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dataiku/security/dataiku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataiku-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dataiku/authentication/dataiku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dataiku-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dataiku/overview
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-audit-recipe-and-jobs-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-audit-recipe-and-jobs-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-bootstrap-project-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-bootstrap-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-browse-managed-folder-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-browse-managed-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-build-dataset-job-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-build-dataset-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-create-dataset-set-schema-build-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-create-dataset-set-schema-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-create-govern-artifact-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-create-govern-artifact-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-create-govern-blueprint-version-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-create-govern-blueprint-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-export-project-bundle-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-export-project-bundle-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-import-and-preload-generation-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-import-and-preload-generation-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-inspect-and-read-dataset-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-inspect-and-read-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-inspect-saved-model-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-inspect-saved-model-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-promote-apinode-generation-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-promote-apinode-generation-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-provision-user-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-provision-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-review-artifact-signoff-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-review-artifact-signoff-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-run-scenario-and-poll-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-run-scenario-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-run-sql-query-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-run-sql-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-tag-project-metadata-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-tag-project-metadata-workflow.yml
- group: design
  href: https://artifacts.apis.io/dataiku/arazzo/dataiku-teardown-project-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dataiku-teardown-project-workflow.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dataiku.com/product/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.dataiku.com/
- group: operate
  title: ''
  type: Community
  url: https://community.dataiku.com/
- group: learn
  title: ''
  type: Academy
  url: https://academy.dataiku.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.dataiku.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dataiku
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dataiku.com/privacy/
- group: start
  title: ''
  type: Portal
  url: https://developer.dataiku.com/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dataiku.com/latest/api-reference/index.html
- group: operate
  title: ''
  type: Support
  url: https://support.dataiku.com/
- group: other
  title: ''
  type: Knowledge Base
  url: https://knowledge.dataiku.com/latest/
- group: operate
  title: ''
  type: ChangeLog
  url: https://doc.dataiku.com/dss/latest/release_notes/index.html
- group: auth
  title: ''
  type: Trust Center
  url: https://www.dataiku.com/legal/trust/
- group: build
  title: ''
  type: Plugins
  url: https://www.dataiku.com/product/plugins/
- group: learn
  title: ''
  type: Webinars
  url: https://www.dataiku.com/stories/webinars/
- group: start
  title: ''
  type: Signup
  url: https://www.dataiku.com/product/get-started/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dataiku
- group: other
  title: ''
  type: X
  url: https://twitter.com/dataiku
- group: design
  href: https://artifacts.apis.io/dataiku/json-ld/dataiku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dataiku-context.jsonld
- group: docs
  href: https://artifacts.apis.io/dataiku/json-schema/dataiku-project-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/dataiku-project-schema.json
- group: docs
  href: https://artifacts.apis.io/dataiku/json-schema/dataiku-dataset-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/dataiku-dataset-schema.json
- group: design
  href: https://artifacts.apis.io/dataiku/vocabulary/dataiku-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dataiku-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dataiku/rules/dataiku-rules.yml
  title: ''
  type: Rules
  url: rules/dataiku-rules.yml
- group: commercial
  href: https://artifacts.apis.io/dataiku/terms/dataiku-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dataiku-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dataiku/privacy/dataiku-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dataiku-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dataiku/compliance/dataiku-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dataiku-compliance.yml
- group: other
  href: https://artifacts.apis.io/dataiku/eligibility/dataiku-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dataiku-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dataiku/ai-preferences/dataiku-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dataiku-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dataiku/data-license/dataiku-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dataiku-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: API reference pages exist but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved from api.dataiku.com or documentation sites.
  evidence:
  - status: 0
    url: https://api.dataiku.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: Dataiku provides an enterprise AI and analytics platform that empowers data teams to collaboratively prepare data, build predictive models, and deploy AI-driven applications at scale. The platform integrates data engineering, machine learning, and operationalization tools, offering a unified environment for data scientists, analysts, and business users to turn data into actionable insights. It supports a wide range of use cases from data preparation to model monitoring, enabling organizations to accelerate AI adoption across the enterprise.
finops:
- has_sources: true
  method: generated
  name: Dataiku Finops
  primary_unit: seat
  service_category: AI Platform
  slug: dataiku-finops
  template: false
image: https://www.dataiku.com/static/img/logo.png
json_schemas:
- name: Artifact
  property_count: 10
  slug: dataiku-artifact
- name: ArtifactSummary
  property_count: 6
  slug: dataiku-artifact-summary
- name: ArtifactSummary
  property_count: 6
  slug: dataiku-artifactsummary
- name: AuthKey
  property_count: 5
  slug: dataiku-auth-key
- name: AuthKey
  property_count: 5
  slug: dataiku-authkey
- name: Blueprint
  property_count: 8
  slug: dataiku-blueprint
- name: BlueprintSummary
  property_count: 5
  slug: dataiku-blueprint-summary
- name: BlueprintVersion
  property_count: 7
  slug: dataiku-blueprint-version
- name: BlueprintVersionSummary
  property_count: 4
  slug: dataiku-blueprint-version-summary
- name: BlueprintSummary
  property_count: 5
  slug: dataiku-blueprintsummary
- name: BlueprintVersion
  property_count: 7
  slug: dataiku-blueprintversion
- name: BlueprintVersionSummary
  property_count: 4
  slug: dataiku-blueprintversionsummary
- name: BundleSummary
  property_count: 4
  slug: dataiku-bundle-summary
- name: BundleSummary
  property_count: 4
  slug: dataiku-bundlesummary
- name: CodeEnv
  property_count: 5
  slug: dataiku-code-env
- name: CodeEnvSummary
  property_count: 2
  slug: dataiku-code-env-summary
- name: CodeEnv
  property_count: 5
  slug: dataiku-codeenv
- name: CodeEnvSummary
  property_count: 2
  slug: dataiku-codeenvsummary
- name: Connection
  property_count: 5
  slug: dataiku-connection
- name: ConnectionSummary
  property_count: 2
  slug: dataiku-connection-summary
- name: ConnectionSummary
  property_count: 2
  slug: dataiku-connectionsummary
- name: CreateArtifactRequest
  property_count: 4
  slug: dataiku-create-artifact-request
- name: CreateAuthKeyRequest
  property_count: 2
  slug: dataiku-create-auth-key-request
- name: CreateBlueprintRequest
  property_count: 3
  slug: dataiku-create-blueprint-request
- name: CreateBlueprintVersionRequest
  property_count: 1
  slug: dataiku-create-blueprint-version-request
- name: CreateBundleRequest
  property_count: 1
  slug: dataiku-create-bundle-request
- name: CreateDatasetRequest
  property_count: 5
  slug: dataiku-create-dataset-request
- name: CreateProjectRequest
  property_count: 3
  slug: dataiku-create-project-request
- name: CreateUserRequest
  property_count: 6
  slug: dataiku-create-user-request
- name: CreateArtifactRequest
  property_count: 4
  slug: dataiku-createartifactrequest
- name: CreateAuthKeyRequest
  property_count: 2
  slug: dataiku-createauthkeyrequest
- name: CreateBlueprintRequest
  property_count: 3
  slug: dataiku-createblueprintrequest
- name: CreateBlueprintVersionRequest
  property_count: 1
  slug: dataiku-createblueprintversionrequest
- name: CreateBundleRequest
  property_count: 1
  slug: dataiku-createbundlerequest
- name: CreateDatasetRequest
  property_count: 5
  slug: dataiku-createdatasetrequest
- name: CreateProjectRequest
  property_count: 3
  slug: dataiku-createprojectrequest
- name: CreateUserRequest
  property_count: 6
  slug: dataiku-createuserrequest
- name: DatasetData
  property_count: 3
  slug: dataiku-dataset-data
- name: DatasetSchema
  property_count: 2
  slug: dataiku-dataset-schema
- name: Dataiku DSS Dataset
  property_count: 14
  slug: dataiku-dataset
- name: DatasetData
  property_count: 3
  slug: dataiku-datasetdata
- name: DatasetSchema
  property_count: 2
  slug: dataiku-datasetschema
- name: DelegateSignOffRequest
  property_count: 2
  slug: dataiku-delegate-sign-off-request
- name: DelegateSignOffRequest
  property_count: 2
  slug: dataiku-delegatesignoffrequest
- name: Endpoint
  property_count: 3
  slug: dataiku-endpoint
- name: FieldSetting
  property_count: 6
  slug: dataiku-fieldsetting
- name: GeneralSettings
  property_count: 4
  slug: dataiku-general-settings
- name: GeneralSettings
  property_count: 4
  slug: dataiku-generalsettings
- name: Generation
  property_count: 5
  slug: dataiku-generation
- name: GenerationSummary
  property_count: 3
  slug: dataiku-generation-summary
- name: GenerationSummary
  property_count: 3
  slug: dataiku-generationsummary
- name: GlobalAPIKey
  property_count: 6
  slug: dataiku-global-apikey
- name: GlobalAPIKey
  property_count: 6
  slug: dataiku-globalapikey
- name: GovernUser
  property_count: 4
  slug: dataiku-governuser
- name: Group
  property_count: 4
  slug: dataiku-group
- name: HealthStatus
  property_count: 2
  slug: dataiku-health-status
- name: HealthStatus
  property_count: 2
  slug: dataiku-healthstatus
- name: Job
  property_count: 7
  slug: dataiku-job
- name: JobSummary
  property_count: 5
  slug: dataiku-job-summary
- name: JobActivity
  property_count: 3
  slug: dataiku-jobactivity
- name: JobSummary
  property_count: 5
  slug: dataiku-jobsummary
- name: ManagedFolderContents
  property_count: 1
  slug: dataiku-managed-folder-contents
- name: ManagedFolder
  property_count: 4
  slug: dataiku-managed-folder
- name: ManagedFolder
  property_count: 4
  slug: dataiku-managedfolder
- name: ManagedFolderContents
  property_count: 1
  slug: dataiku-managedfoldercontents
- name: Meaning
  property_count: 4
  slug: dataiku-meaning
- name: Metrics
  property_count: 5
  slug: dataiku-metrics
- name: ModelEvaluationStoreSummary
  property_count: 3
  slug: dataiku-model-evaluation-store-summary
- name: ModelEvaluationStoreSummary
  property_count: 3
  slug: dataiku-modelevaluationstoresummary
- name: ModelVersion
  property_count: 3
  slug: dataiku-modelversion
- name: Plugin
  property_count: 6
  slug: dataiku-plugin
- name: PluginSummary
  property_count: 4
  slug: dataiku-plugin-summary
- name: PluginSummary
  property_count: 4
  slug: dataiku-pluginsummary
- name: ProjectMetadata
  property_count: 5
  slug: dataiku-project-metadata
- name: Dataiku DSS Project
  property_count: 12
  slug: dataiku-project
- name: ProjectSummary
  property_count: 4
  slug: dataiku-project-summary
- name: ProjectMetadata
  property_count: 5
  slug: dataiku-projectmetadata
- name: ProjectSummary
  property_count: 4
  slug: dataiku-projectsummary
- name: Recipe
  property_count: 8
  slug: dataiku-recipe
- name: RecipeSummary
  property_count: 3
  slug: dataiku-recipe-summary
- name: RecipeSummary
  property_count: 3
  slug: dataiku-recipesummary
- name: Role
  property_count: 4
  slug: dataiku-role
- name: SavedModel
  property_count: 6
  slug: dataiku-saved-model
- name: SavedModelSummary
  property_count: 4
  slug: dataiku-saved-model-summary
- name: SavedModel
  property_count: 6
  slug: dataiku-savedmodel
- name: SavedModelSummary
  property_count: 4
  slug: dataiku-savedmodelsummary
- name: ScenarioLight
  property_count: 3
  slug: dataiku-scenario-light
- name: ScenarioRun
  property_count: 4
  slug: dataiku-scenario-run
- name: Scenario
  property_count: 7
  slug: dataiku-scenario
- name: ScenarioSummary
  property_count: 5
  slug: dataiku-scenario-summary
- name: ScenarioLight
  property_count: 3
  slug: dataiku-scenariolight
- name: ScenarioRun
  property_count: 4
  slug: dataiku-scenariorun
- name: ScenarioSummary
  property_count: 5
  slug: dataiku-scenariosummary
- name: SchemaColumn
  property_count: 4
  slug: dataiku-schemacolumn
- name: Service
  property_count: 5
  slug: dataiku-service
- name: ServiceSummary
  property_count: 4
  slug: dataiku-service-summary
- name: ServiceSummary
  property_count: 4
  slug: dataiku-servicesummary
- name: SignOffReviewRequest
  property_count: 2
  slug: dataiku-sign-off-review-request
- name: SignOffReview
  property_count: 4
  slug: dataiku-sign-off-review
- name: SignOff
  property_count: 5
  slug: dataiku-sign-off
- name: SignOff
  property_count: 5
  slug: dataiku-signoff
- name: SignOffConfiguration
  property_count: 1
  slug: dataiku-signoffconfiguration
- name: SignOffReview
  property_count: 4
  slug: dataiku-signoffreview
- name: SignOffReviewRequest
  property_count: 2
  slug: dataiku-signoffreviewrequest
- name: SignOffStep
  property_count: 5
  slug: dataiku-signoffstep
- name: SqlQueryRequest
  property_count: 4
  slug: dataiku-sql-query-request
- name: SqlQueryResult
  property_count: 2
  slug: dataiku-sql-query-result
- name: SqlQueryRequest
  property_count: 4
  slug: dataiku-sqlqueryrequest
- name: SqlQueryResult
  property_count: 2
  slug: dataiku-sqlqueryresult
- name: StartJobRequest
  property_count: 1
  slug: dataiku-start-job-request
- name: StartJobRequest
  property_count: 1
  slug: dataiku-startjobrequest
- name: Tag
  property_count: 3
  slug: dataiku-tag
- name: User
  property_count: 6
  slug: dataiku-user
- name: WorkflowConfiguration
  property_count: 2
  slug: dataiku-workflowconfiguration
- name: WorkflowStatus
  property_count: 3
  slug: dataiku-workflowstatus
- name: WorkflowTransition
  property_count: 2
  slug: dataiku-workflowtransition
json_structures:
- name: Dataiku Structure
  property_count: 0
  slug: dataiku-structure
jsonld:
- class_count: 0
  name: Dataiku Context
  property_count: 14
  slug: dataiku-context
layout: provider
modified: '2026-05-19'
name: Dataiku
nav: Providers
network: true
overview: 'Dataiku publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Artifact Sign-Offs API, Artifacts API, Authentication API, and 31 more. Tagged areas include Analytics, Artificial Intelligence, Data Platform, Data Science, and Machine Learning.


  The Dataiku catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Dataiku''s developer surface includes authentication, getting-started guide, documentation, academy / training, engineering blog, GitHub presence, developer portal, and 64 more developer resources.'
plans:
- name: Dataiku Plans Pricing
  plan_count: 3
  slug: dataiku-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Dataiku Rate Limits
  slug: dataiku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Dataiku — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: dataiku-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Dataiku API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: dataiku-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.17
  coverage:
    artifact_dirs: 43
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 74.9
    developer_ergonomics: 48.2
    discoverability: 82.1
    operational_transparency: 35.7
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dataiku/dataiku-2026-06-20T175643.png
security:
- kind: authentication
  name: Dataiku Authentication
  slug: dataiku-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dataiku Domain Security
  slug: dataiku-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dataiku Vulnerability Disclosure
  slug: dataiku-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: dataiku-create-and-get-project
  slug: dataiku-create-and-get-project
- name: dataiku-get-dataset-schema
  slug: dataiku-get-dataset-schema
- name: dataiku-list-and-get-services
  slug: dataiku-list-and-get-services
- name: dataiku-run-job
  slug: dataiku-run-job
- name: dataiku-run-scenario-and-check-status
  slug: dataiku-run-scenario-and-check-status
slug: dataiku
tags:
- Analytics
- Artificial Intelligence
- Data Platform
- Data Science
- Machine Learning
website: https://www.dataiku.com/
---
