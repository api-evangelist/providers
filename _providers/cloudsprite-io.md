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
    agent_skills: documented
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
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 495
  human_in_the_loop: 21
  name: CloudSprite Agentic Access
  operation_count: 933
  slug: cloudsprite-io-agentic-access
  summary_line: 933 operations · 495 acting · 21 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration, no API key) that lets Claude, Cursor, Codex, Grok and other MCP clients read and change CloudSprite data with t
  name: CloudSprite MCP Server
  slug: cloudsprite-mcp
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The account API from CloudSprite, for account.
  name: CloudSprite Account API
  slug: cloudsprite-io-account-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The api_keys API from CloudSprite, for api_keys.
  name: CloudSprite API Keys API
  slug: cloudsprite-io-api-keys-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The assistant API from CloudSprite, for assistant.
  name: CloudSprite Assistant API
  slug: cloudsprite-io-assistant-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The assistant-lessons API from CloudSprite, for assistant-lessons.
  name: CloudSprite Assistant Lessons API
  slug: cloudsprite-io-assistant-lessons-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The auth API from CloudSprite, for auth.
  name: CloudSprite Auth API
  slug: cloudsprite-io-auth-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The beacons API from CloudSprite, for beacons.
  name: CloudSprite Beacons API
  slug: cloudsprite-io-beacons-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The billing API from CloudSprite, for billing.
  name: CloudSprite Billing API
  slug: cloudsprite-io-billing-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The billing-controls API from CloudSprite, for billing-controls.
  name: CloudSprite Billing Controls API
  slug: cloudsprite-io-billing-controls-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The bootstrap API from CloudSprite, for bootstrap.
  name: CloudSprite Bootstrap API
  slug: cloudsprite-io-bootstrap-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The config API from CloudSprite, for config.
  name: CloudSprite Config API
  slug: cloudsprite-io-config-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The datafiles API from CloudSprite, for datafiles.
  name: CloudSprite Datafiles API
  slug: cloudsprite-io-datafiles-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The datafiles-multipart API from CloudSprite, for datafiles-multipart.
  name: CloudSprite Datafiles Multipart API
  slug: cloudsprite-io-datafiles-multipart-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The dataset-equations API from CloudSprite, for dataset-equations.
  name: CloudSprite Dataset Equations API
  slug: cloudsprite-io-dataset-equations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The dataset-measurements API from CloudSprite, for dataset-measurements.
  name: CloudSprite Dataset Measurements API
  slug: cloudsprite-io-dataset-measurements-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The dataset-metadata-assessments API from CloudSprite, for dataset-metadata-assessments.
  name: CloudSprite Dataset Metadata Assessments API
  slug: cloudsprite-io-dataset-metadata-assessments-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The dataset-notes API from CloudSprite, for dataset-notes.
  name: CloudSprite Dataset Notes API
  slug: cloudsprite-io-dataset-notes-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The datasets API from CloudSprite, for datasets.
  name: CloudSprite Datasets API
  slug: cloudsprite-io-datasets-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The diagnostics API from CloudSprite, for diagnostics.
  name: CloudSprite Diagnostics API
  slug: cloudsprite-io-diagnostics-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The engineering-automation API from CloudSprite, for engineering-automation.
  name: CloudSprite Engineering Automation API
  slug: cloudsprite-io-engineering-automation-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The engineering-execution API from CloudSprite, for engineering-execution.
  name: CloudSprite Engineering Execution API
  slug: cloudsprite-io-engineering-execution-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The engineering-planning API from CloudSprite, for engineering-planning.
  name: CloudSprite Engineering Planning API
  slug: cloudsprite-io-engineering-planning-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The equations API from CloudSprite, for equations.
  name: CloudSprite Equations API
  slug: cloudsprite-io-equations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The events API from CloudSprite, for events.
  name: CloudSprite Events API
  slug: cloudsprite-io-events-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The figures API from CloudSprite, for figures.
  name: CloudSprite Figures API
  slug: cloudsprite-io-figures-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-al API from CloudSprite, for foundry-al.
  name: CloudSprite Foundry Al API
  slug: cloudsprite-io-foundry-al-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-analysis API from CloudSprite, for foundry-analysis.
  name: CloudSprite Foundry Analysis API
  slug: cloudsprite-io-foundry-analysis-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry API from CloudSprite, for foundry.
  name: CloudSprite Foundry API
  slug: cloudsprite-io-foundry-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-browse API from CloudSprite, for foundry-browse.
  name: CloudSprite Foundry Browse API
  slug: cloudsprite-io-foundry-browse-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-claims API from CloudSprite, for foundry-claims.
  name: CloudSprite Foundry Claims API
  slug: cloudsprite-io-foundry-claims-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-completeness API from CloudSprite, for foundry-completeness.
  name: CloudSprite Foundry Completeness API
  slug: cloudsprite-io-foundry-completeness-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-configuration API from CloudSprite, for foundry-configuration.
  name: CloudSprite Foundry Configuration API
  slug: cloudsprite-io-foundry-configuration-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-embed API from CloudSprite, for foundry-embed.
  name: CloudSprite Foundry Embed API
  slug: cloudsprite-io-foundry-embed-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-evaluations API from CloudSprite, for foundry-evaluations.
  name: CloudSprite Foundry Evaluations API
  slug: cloudsprite-io-foundry-evaluations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-evidence API from CloudSprite, for foundry-evidence.
  name: CloudSprite Foundry Evidence API
  slug: cloudsprite-io-foundry-evidence-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-export API from CloudSprite, for foundry-export.
  name: CloudSprite Foundry Export API
  slug: cloudsprite-io-foundry-export-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-factory API from CloudSprite, for foundry-factory.
  name: CloudSprite Foundry Factory API
  slug: cloudsprite-io-foundry-factory-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-governance API from CloudSprite, for foundry-governance.
  name: CloudSprite Foundry Governance API
  slug: cloudsprite-io-foundry-governance-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-investigations API from CloudSprite, for foundry-investigations.
  name: CloudSprite Foundry Investigations API
  slug: cloudsprite-io-foundry-investigations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-lineage API from CloudSprite, for foundry-lineage.
  name: CloudSprite Foundry Lineage API
  slug: cloudsprite-io-foundry-lineage-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-models API from CloudSprite, for foundry-models.
  name: CloudSprite Foundry Models API
  slug: cloudsprite-io-foundry-models-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-qc API from CloudSprite, for foundry-qc.
  name: CloudSprite Foundry Qc API
  slug: cloudsprite-io-foundry-qc-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-rationale API from CloudSprite, for foundry-rationale.
  name: CloudSprite Foundry Rationale API
  slug: cloudsprite-io-foundry-rationale-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-retention API from CloudSprite, for foundry-retention.
  name: CloudSprite Foundry Retention API
  slug: cloudsprite-io-foundry-retention-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-retrieval API from CloudSprite, for foundry-retrieval.
  name: CloudSprite Foundry Retrieval API
  slug: cloudsprite-io-foundry-retrieval-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-rules API from CloudSprite, for foundry-rules.
  name: CloudSprite Foundry Rules API
  slug: cloudsprite-io-foundry-rules-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-scenarios API from CloudSprite, for foundry-scenarios.
  name: CloudSprite Foundry Scenarios API
  slug: cloudsprite-io-foundry-scenarios-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-schema API from CloudSprite, for foundry-schema.
  name: CloudSprite Foundry Schema API
  slug: cloudsprite-io-foundry-schema-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-semantics API from CloudSprite, for foundry-semantics.
  name: CloudSprite Foundry Semantics API
  slug: cloudsprite-io-foundry-semantics-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The foundry-training-releases API from CloudSprite, for foundry-training-releases.
  name: CloudSprite Foundry Training Releases API
  slug: cloudsprite-io-foundry-training-releases-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The instrument-catalog API from CloudSprite, for instrument-catalog.
  name: CloudSprite Instrument Catalog API
  slug: cloudsprite-io-instrument-catalog-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The instruments API from CloudSprite, for instruments.
  name: CloudSprite Instruments API
  slug: cloudsprite-io-instruments-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The integrations API from CloudSprite, for integrations.
  name: CloudSprite Integrations API
  slug: cloudsprite-io-integrations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The invitations API from CloudSprite, for invitations.
  name: CloudSprite Invitations API
  slug: cloudsprite-io-invitations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The iot-presence API from CloudSprite, for iot-presence.
  name: CloudSprite Iot Presence API
  slug: cloudsprite-io-iot-presence-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The iot-provisioning-internal API from CloudSprite, for iot-provisioning-internal.
  name: CloudSprite Iot Provisioning Internal API
  slug: cloudsprite-io-iot-provisioning-internal-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The journal API from CloudSprite, for journal.
  name: CloudSprite Journal API
  slug: cloudsprite-io-journal-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The lineage API from CloudSprite, for lineage.
  name: CloudSprite Lineage API
  slug: cloudsprite-io-lineage-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The mira-funding API from CloudSprite, for mira-funding.
  name: CloudSprite Mira Funding API
  slug: cloudsprite-io-mira-funding-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebook-attachments API from CloudSprite, for notebook-attachments.
  name: CloudSprite Notebook Attachments API
  slug: cloudsprite-io-notebook-attachments-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebook-computed-traces API from CloudSprite, for notebook-computed-traces.
  name: CloudSprite Notebook Computed Traces API
  slug: cloudsprite-io-notebook-computed-traces-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebook-equations API from CloudSprite, for notebook-equations.
  name: CloudSprite Notebook Equations API
  slug: cloudsprite-io-notebook-equations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebook-measurements API from CloudSprite, for notebook-measurements.
  name: CloudSprite Notebook Measurements API
  slug: cloudsprite-io-notebook-measurements-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebook-notes API from CloudSprite, for notebook-notes.
  name: CloudSprite Notebook Notes API
  slug: cloudsprite-io-notebook-notes-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebook-traces API from CloudSprite, for notebook-traces.
  name: CloudSprite Notebook Traces API
  slug: cloudsprite-io-notebook-traces-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebook-versions API from CloudSprite, for notebook-versions.
  name: CloudSprite Notebook Versions API
  slug: cloudsprite-io-notebook-versions-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The notebooks API from CloudSprite, for notebooks.
  name: CloudSprite Notebooks API
  slug: cloudsprite-io-notebooks-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The ORB Commissioning API from CloudSprite, for orb commissioning.
  name: CloudSprite ORB Commissioning API
  slug: cloudsprite-io-orb-commissioning-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The orbs API from CloudSprite, for orbs.
  name: CloudSprite Orbs API
  slug: cloudsprite-io-orbs-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The parameter-templates API from CloudSprite, for parameter-templates.
  name: CloudSprite Parameter Templates API
  slug: cloudsprite-io-parameter-templates-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The parameter-values API from CloudSprite, for parameter-values.
  name: CloudSprite Parameter Values API
  slug: cloudsprite-io-parameter-values-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The parameters API from CloudSprite, for parameters.
  name: CloudSprite Parameters API
  slug: cloudsprite-io-parameters-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The project-members API from CloudSprite, for project-members.
  name: CloudSprite Project Members API
  slug: cloudsprite-io-project-members-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The projects API from CloudSprite, for projects.
  name: CloudSprite Projects API
  slug: cloudsprite-io-projects-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The public-share API from CloudSprite, for public-share.
  name: CloudSprite Public Share API
  slug: cloudsprite-io-public-share-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The rbac-admin API from CloudSprite, for rbac-admin.
  name: CloudSprite Rbac Admin API
  slug: cloudsprite-io-rbac-admin-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The rbac API from CloudSprite, for rbac.
  name: CloudSprite Rbac API
  slug: cloudsprite-io-rbac-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The report-attachments API from CloudSprite, for report-attachments.
  name: CloudSprite Report Attachments API
  slug: cloudsprite-io-report-attachments-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The report-exports API from CloudSprite, for report-exports.
  name: CloudSprite Report Exports API
  slug: cloudsprite-io-report-exports-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The reports API from CloudSprite, for reports.
  name: CloudSprite Reports API
  slug: cloudsprite-io-reports-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The required-parameter-policies API from CloudSprite, for required-parameter-policies.
  name: CloudSprite Required Parameter Policies API
  slug: cloudsprite-io-required-parameter-policies-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The script-runner API from CloudSprite, for script-runner.
  name: CloudSprite Script Runner API
  slug: cloudsprite-io-script-runner-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The script-runs API from CloudSprite, for script-runs.
  name: CloudSprite Script Runs API
  slug: cloudsprite-io-script-runs-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The script-versions API from CloudSprite, for script-versions.
  name: CloudSprite Script Versions API
  slug: cloudsprite-io-script-versions-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The scripts API from CloudSprite, for scripts.
  name: CloudSprite Scripts API
  slug: cloudsprite-io-scripts-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The search API from CloudSprite, for search.
  name: CloudSprite Search API
  slug: cloudsprite-io-search-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The setup-artifacts API from CloudSprite, for setup-artifacts.
  name: CloudSprite Setup Artifacts API
  slug: cloudsprite-io-setup-artifacts-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The sftp-credentials API from CloudSprite, for sftp-credentials.
  name: CloudSprite Sftp Credentials API
  slug: cloudsprite-io-sftp-credentials-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The share-links API from CloudSprite, for share-links.
  name: CloudSprite Share Links API
  slug: cloudsprite-io-share-links-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The share-viewer API from CloudSprite, for share-viewer.
  name: CloudSprite Share Viewer API
  slug: cloudsprite-io-share-viewer-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The staff API from CloudSprite, for staff.
  name: CloudSprite Staff API
  slug: cloudsprite-io-staff-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The staff-audit API from CloudSprite, for staff-audit.
  name: CloudSprite Staff Audit API
  slug: cloudsprite-io-staff-audit-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The staff-fleet API from CloudSprite, for staff-fleet.
  name: CloudSprite Staff Fleet API
  slug: cloudsprite-io-staff-fleet-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The storage-policy API from CloudSprite, for storage-policy.
  name: CloudSprite Storage Policy API
  slug: cloudsprite-io-storage-policy-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The tags API from CloudSprite, for tags.
  name: CloudSprite Tags API
  slug: cloudsprite-io-tags-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The team-consents API from CloudSprite, for team-consents.
  name: CloudSprite Team Consents API
  slug: cloudsprite-io-team-consents-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The team-invitations API from CloudSprite, for team-invitations.
  name: CloudSprite Team Invitations API
  slug: cloudsprite-io-team-invitations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The team-memberships API from CloudSprite, for team-memberships.
  name: CloudSprite Team Memberships API
  slug: cloudsprite-io-team-memberships-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The teams API from CloudSprite, for teams.
  name: CloudSprite Teams API
  slug: cloudsprite-io-teams-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The tenant-invitations API from CloudSprite, for tenant-invitations.
  name: CloudSprite Tenant Invitations API
  slug: cloudsprite-io-tenant-invitations-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The tenant-members API from CloudSprite, for tenant-members.
  name: CloudSprite Tenant Members API
  slug: cloudsprite-io-tenant-members-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The tenants API from CloudSprite, for tenants.
  name: CloudSprite Tenants API
  slug: cloudsprite-io-tenants-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The users API from CloudSprite, for users.
  name: CloudSprite Users API
  slug: cloudsprite-io-users-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The views API from CloudSprite, for views.
  name: CloudSprite Views API
  slug: cloudsprite-io-views-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The visualizer-template-assignments API from CloudSprite, for visualizer-template-assignments.
  name: CloudSprite Visualizer Template Assignments API
  slug: cloudsprite-io-visualizer-template-assignments-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The visualizer-templates API from CloudSprite, for visualizer-templates.
  name: CloudSprite Visualizer Templates API
  slug: cloudsprite-io-visualizer-templates-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The workflow-runs API from CloudSprite, for workflow-runs.
  name: CloudSprite Workflow Runs API
  slug: cloudsprite-io-workflow-runs-api
- baseURL: https://api.cloudsprite.io
  baseurl_source: declared
  description: The workflows API from CloudSprite, for workflows.
  name: CloudSprite Workflows API
  slug: cloudsprite-io-workflows-api
artifact_total: 127
common:
- group: build
  href: https://artifacts.apis.io/cloudsprite-io/integrations/cloudsprite-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cloudsprite-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudsprite-io/agentic-access/cloudsprite-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudsprite-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cloudsprite-io/rate-limits/cloudsprite-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudsprite-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/rules/cloudsprite-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudsprite-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/json-ld/cloudsprite-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudsprite-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/vocabulary/cloudsprite-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudsprite-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudsprite-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/data-model/cloudsprite-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudsprite-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/cloudsprite-io/cli/cloudsprite-io-cli.yml
  title: ''
  type: CLI
  url: cli/cloudsprite-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/cloudsprite-io/changelog/cloudsprite-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudsprite-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/conventions/cloudsprite-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudsprite-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/conventions/cloudsprite-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudsprite-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cloudsprite-io/lifecycle/cloudsprite-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cloudsprite-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/lifecycle/cloudsprite-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudsprite-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/errors/cloudsprite-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudsprite-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudsprite-io/conformance/cloudsprite-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudsprite-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloudsprite-io/overlays/cloudsprite-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudsprite-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloudsprite-io/llms/cloudsprite-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudsprite-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cloudsprite-io/mcp/cloudsprite-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cloudsprite-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudsprite-io/mcp/cloudsprite-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudsprite-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudsprite-io/well-known/cloudsprite-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudsprite-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudsprite-io/hosts/cloudsprite-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudsprite-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudsprite-io/vendors/cloudsprite-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudsprite-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudsprite-io/packages/cloudsprite-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudsprite-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudsprite-io/packages/cloudsprite-io-packages.yml
  title: ''
  type: Packages
  url: packages/cloudsprite-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.cloudsprite.io/
- group: auth
  href: https://artifacts.apis.io/cloudsprite-io/authentication/cloudsprite-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudsprite-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudsprite-io/security/cloudsprite-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudsprite-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudsprite.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudsprite.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudsprite.io/platform/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloudsprite.io/sdk-reference/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloudsprite.io/platform/release-notes/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudsprite-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudsprite.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudsprite.io/privacy
created: '2026-12-24'
description: CloudSprite (operated by Brushfield Ventures LLC d/b/a CloudSprite) is a test and measurement data platform for hardware teams and their AI agents. Engineers capture, store, search and analyze RF and waveform measurements (Touchstone S-parameter, CSV and image files) with the conditions they were taken under, compare traces in notebooks, publish computed results with lineage, and work with the data through a Python SDK, a Claude connector and plugin, and AI assistants connected over MCP.
image: https://cloudsprite.io/cloudsprite-og.png
json_schemas:
- name: ClaimDetailOut
  property_count: 26
  slug: cloudsprite-io-claim-detail-out
- name: DatasetSchema
  property_count: 31
  slug: cloudsprite-io-dataset-schema
- name: EventIn
  property_count: 24
  slug: cloudsprite-io-event-in
- name: OrbDetailOut
  property_count: 31
  slug: cloudsprite-io-orb-detail-out
- name: ScriptRunReportResponseSchema
  property_count: 41
  slug: cloudsprite-io-script-run-report-response-schema
- name: ScriptRunSchema
  property_count: 39
  slug: cloudsprite-io-script-run-schema
jsonld:
- class_count: 120
  name: Cloudsprite Io Context
  property_count: 261
  slug: cloudsprite-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server (connector) for the CloudSprite test and measurement data platform. Signs in as the user via OAuth 2.1 and sees only the orgs, teams and projects the user's role allows. Cal
  name: CloudSprite MCP Server
  slug: cloudsprite-mcp-server
modified: '2026-12-24'
name: CloudSprite
nav: Providers
network: true
overview: 'CloudSprite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 108 APIs, including Account API, API Keys API, Assistant API, and 105 more. Tagged areas include Company, Test and Measurement, Hardware Engineering, RF Engineering, and S-Parameters.


  The CloudSprite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CloudSprite''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, and 30 more developer resources.'
plans:
- name: CloudSprite Plans Pricing
  plan_count: 0
  slug: cloudsprite-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: CloudSprite Rate Limits
  slug: cloudsprite-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CloudSprite API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 10
  slug: cloudsprite-io-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 47.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 29
    catalog_earned: 61.2
    catalog_earned_first_party: 0.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 107
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: CloudSprite Authentication
  slug: cloudsprite-io-authentication
  summary_line: http · 5 schemes
- kind: domain-security
  name: CloudSprite Domain Security
  slug: cloudsprite-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: find-and-tag-datasets
  slug: cloudsprite-io-find-and-tag-datasets
  url: https://artifacts.apis.io/cloudsprite-io/skills/cloudsprite-io-find-and-tag-datasets.md
- name: mixed-mode-analysis
  slug: cloudsprite-io-mixed-mode-analysis
  url: https://artifacts.apis.io/cloudsprite-io/skills/cloudsprite-io-mixed-mode-analysis.md
- name: run-cloud-script
  slug: cloudsprite-io-run-cloud-script
  url: https://artifacts.apis.io/cloudsprite-io/skills/cloudsprite-io-run-cloud-script.md
- name: set-scope-and-search
  slug: cloudsprite-io-set-scope-and-search
  url: https://artifacts.apis.io/cloudsprite-io/skills/cloudsprite-io-set-scope-and-search.md
- name: waveform-correlation-qc
  slug: cloudsprite-io-waveform-correlation-qc
  url: https://artifacts.apis.io/cloudsprite-io/skills/cloudsprite-io-waveform-correlation-qc.md
slug: cloudsprite-io
tags:
- Company
- Test and Measurement
- Hardware Engineering
- RF Engineering
- S-Parameters
- Data Platform
- MCP
- Python SDK
website: https://cloudsprite.io/
---
