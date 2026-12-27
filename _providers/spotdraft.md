---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 1
  name: SpotDraft Agentic Access
  operation_count: 182
  slug: spotdraft-agentic-access
  summary_line: 182 operations · 104 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Contract creation, retrieval, updates, previews, downloads, uploads, and lifecycle actions across public API versions.
  name: SpotDraft V1 Contract APIs API
  slug: spotdraft-v1-contract-apis-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Render stored public email audit HTML for preview and troubleshooting.
  name: SpotDraft V1 Emails API
  slug: spotdraft-v1-emails-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Public legal intake endpoints for intake submission, detail, attachments, and tasks.
  name: SpotDraft V1 Legal Intake API
  slug: spotdraft-v1-legal-intake-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Native integration helpers for embedded SpotDraft workflows.
  name: SpotDraft V1 Native Integrations API
  slug: spotdraft-v1-native-integrations-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Legacy obligation-type reference endpoints.
  name: SpotDraft V1 Obligation Types API
  slug: spotdraft-v1-obligation-types-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List templates, inspect template fields, and read template details across public API versions.
  name: SpotDraft V1 Templates API
  slug: spotdraft-v1-templates-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List users, list roles, manage role membership, invite users, and update user access across public API versions.
  name: SpotDraft V1 Users API
  slug: spotdraft-v1-users-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Create webhook subscriptions, inspect sample payloads, validate deliveries, and manage webhook secrets across public API versions.
  name: SpotDraft V1 Webhooks API
  slug: spotdraft-v1-webhooks-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read-only analytics SQL execution and related analytics catalog guidance.
  name: SpotDraft V2.1 Analytics Query API
  slug: spotdraft-v2-1-analytics-query-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Clickwrap agreement preview, consent status, and contract creation endpoints.
  name: SpotDraft V2.1 Clickwrap API
  slug: spotdraft-v2-1-clickwrap-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read contract comments and activity history across public API versions.
  name: SpotDraft V2.1 Contract Activity API
  slug: spotdraft-v2-1-contract-activity-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Contract creation, retrieval, updates, previews, downloads, uploads, and lifecycle actions across public API versions.
  name: SpotDraft V2.1 Contract APIs API
  slug: spotdraft-v2-1-contract-apis-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Review contract approvals, approvers, and approval actions across public API versions.
  name: SpotDraft V2.1 Contract Approvals API
  slug: spotdraft-v2-1-contract-approvals-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read and update integration-owned external metadata attached to a contract.
  name: SpotDraft V2.1 Contract External Metadata API
  slug: spotdraft-v2-1-contract-external-metadata-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Discover available contract search filters and facet values.
  name: SpotDraft V2.1 Contract Facets API
  slug: spotdraft-v2-1-contract-facets-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Invite, uninvite, and manage contract participants and invited roles across public API versions.
  name: SpotDraft V2.1 Contract Invitations API
  slug: spotdraft-v2-1-contract-invitations-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List workspace-level or contract-type-level contract metadata definitions. Legacy API paths may still use key-pointer naming.
  name: SpotDraft V2.1 Contract Metadata Definitions API
  slug: spotdraft-v2-1-contract-metadata-definitions-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read and update contract metadata values for a specific contract. Legacy API paths may still use key-pointer naming.
  name: SpotDraft V2.1 Contract Metadata Values API
  slug: spotdraft-v2-1-contract-metadata-values-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read and update contract notes across public API versions.
  name: SpotDraft V2.1 Contract Notes API
  slug: spotdraft-v2-1-contract-notes-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List and inspect obligations generated from a contract.
  name: SpotDraft V2.1 Contract Obligations API
  slug: spotdraft-v2-1-contract-obligations-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Browse contract types, questionnaire definitions, and contract-type metadata.
  name: SpotDraft V2.1 Contract Types API
  slug: spotdraft-v2-1-contract-types-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Retrieve contract version history and generated artifacts such as PDF and DOCX.
  name: SpotDraft V2.1 Contract Versions API
  slug: spotdraft-v2-1-contract-versions-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Create, search, and manage counterparties across public API versions.
  name: SpotDraft V2.1 Counterparties API
  slug: spotdraft-v2-1-counterparties-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Organization and organization-type lookups across public API versions.
  name: SpotDraft V2.1 Organizations API
  slug: spotdraft-v2-1-organizations-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Recipient lookups and participant-facing contract resources across public API versions.
  name: SpotDraft V2.1 Recipients API
  slug: spotdraft-v2-1-recipients-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Sidebar APIs for legal questions, contract query workflows, and related AI-assisted experiences.
  name: SpotDraft V2.1 Sidebar API
  slug: spotdraft-v2-1-sidebar-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Task and reminder workflows across public API versions.
  name: SpotDraft V2.1 Tasks and Reminders API
  slug: spotdraft-v2-1-tasks-and-reminders-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List templates, inspect template fields, and read template details across public API versions.
  name: SpotDraft V2.1 Templates API
  slug: spotdraft-v2-1-templates-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List users, list roles, manage role membership, invite users, and update user access across public API versions.
  name: SpotDraft V2.1 Users API
  slug: spotdraft-v2-1-users-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Create webhook subscriptions, inspect sample payloads, validate deliveries, and manage webhook secrets across public API versions.
  name: SpotDraft V2.1 Webhooks API
  slug: spotdraft-v2-1-webhooks-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Download workspace files through signed URLs.
  name: SpotDraft V2.1 Workspace Files API
  slug: spotdraft-v2-1-workspace-files-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Create and manage workspace tags used to categorize and filter contracts.
  name: SpotDraft V2.1 Workspace Tags API
  slug: spotdraft-v2-1-workspace-tags-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Workspace-scoped helper endpoints exposed publicly.
  name: SpotDraft V2.1 Workspaces API
  slug: spotdraft-v2-1-workspaces-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read contract comments and activity history across public API versions.
  name: SpotDraft V2 Contract Activity API
  slug: spotdraft-v2-contract-activity-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Contract creation, retrieval, updates, previews, downloads, uploads, and lifecycle actions across public API versions.
  name: SpotDraft V2 Contract APIs API
  slug: spotdraft-v2-contract-apis-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Review contract approvals, approvers, and approval actions across public API versions.
  name: SpotDraft V2 Contract Approvals API
  slug: spotdraft-v2-contract-approvals-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Invite, uninvite, and manage contract participants and invited roles across public API versions.
  name: SpotDraft V2 Contract Invitations API
  slug: spotdraft-v2-contract-invitations-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List workspace-level or contract-type-level contract metadata definitions. Legacy API paths may still use key-pointer naming.
  name: SpotDraft V2 Contract Metadata Definitions API
  slug: spotdraft-v2-contract-metadata-definitions-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read and update contract metadata values for a specific contract. Legacy API paths may still use key-pointer naming.
  name: SpotDraft V2 Contract Metadata Values API
  slug: spotdraft-v2-contract-metadata-values-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Read and update contract notes across public API versions.
  name: SpotDraft V2 Contract Notes API
  slug: spotdraft-v2-contract-notes-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Browse contract types, questionnaire definitions, and contract-type metadata.
  name: SpotDraft V2 Contract Types API
  slug: spotdraft-v2-contract-types-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Retrieve contract version history and generated artifacts such as PDF and DOCX.
  name: SpotDraft V2 Contract Versions API
  slug: spotdraft-v2-contract-versions-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Create, search, and manage counterparties across public API versions.
  name: SpotDraft V2 Counterparties API
  slug: spotdraft-v2-counterparties-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Organization and organization-type lookups across public API versions.
  name: SpotDraft V2 Organizations API
  slug: spotdraft-v2-organizations-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Recipient lookups and participant-facing contract resources across public API versions.
  name: SpotDraft V2 Recipients API
  slug: spotdraft-v2-recipients-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: Task and reminder workflows across public API versions.
  name: SpotDraft V2 Tasks and Reminders API
  slug: spotdraft-v2-tasks-and-reminders-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List templates, inspect template fields, and read template details across public API versions.
  name: SpotDraft V2 Templates API
  slug: spotdraft-v2-templates-api
- baseURL: https://api.us.spotdraft.com
  baseurl_source: declared
  description: List users, list roles, manage role membership, invite users, and update user access across public API versions.
  name: SpotDraft V2 Users API
  slug: spotdraft-v2-users-api
artifact_total: 164
collections:
- collection_type: postman
  name: SpotDraft V1 Contract APIs API
  slug: postman-spotdraft-v1-contract-apis-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V1 Emails API
  slug: postman-spotdraft-v1-emails-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V1 Legal Intake API
  slug: postman-spotdraft-v1-legal-intake-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V1 Native Integrations API
  slug: postman-spotdraft-v1-native-integrations-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V1 Obligation Types API
  slug: postman-spotdraft-v1-obligation-types-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V1 Templates API
  slug: postman-spotdraft-v1-templates-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V1 Users API
  slug: postman-spotdraft-v1-users-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V1 Webhooks API
  slug: postman-spotdraft-v1-webhooks-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Analytics Query API
  slug: postman-spotdraft-v2-1-analytics-query-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Clickwrap API
  slug: postman-spotdraft-v2-1-clickwrap-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Activity API
  slug: postman-spotdraft-v2-1-contract-activity-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract APIs API
  slug: postman-spotdraft-v2-1-contract-apis-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Approvals API
  slug: postman-spotdraft-v2-1-contract-approvals-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract External Metadata API
  slug: postman-spotdraft-v2-1-contract-external-metadata-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Facets API
  slug: postman-spotdraft-v2-1-contract-facets-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Invitations API
  slug: postman-spotdraft-v2-1-contract-invitations-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Metadata Definitions API
  slug: postman-spotdraft-v2-1-contract-metadata-definitions-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Metadata Values API
  slug: postman-spotdraft-v2-1-contract-metadata-values-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Notes API
  slug: postman-spotdraft-v2-1-contract-notes-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Obligations API
  slug: postman-spotdraft-v2-1-contract-obligations-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Types API
  slug: postman-spotdraft-v2-1-contract-types-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Contract Versions API
  slug: postman-spotdraft-v2-1-contract-versions-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Counterparties API
  slug: postman-spotdraft-v2-1-counterparties-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Organizations API
  slug: postman-spotdraft-v2-1-organizations-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Recipients API
  slug: postman-spotdraft-v2-1-recipients-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Sidebar API
  slug: postman-spotdraft-v2-1-sidebar-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Tasks and Reminders API
  slug: postman-spotdraft-v2-1-tasks-and-reminders-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Templates API
  slug: postman-spotdraft-v2-1-templates-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Users API
  slug: postman-spotdraft-v2-1-users-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Webhooks API
  slug: postman-spotdraft-v2-1-webhooks-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Workspace Files API
  slug: postman-spotdraft-v2-1-workspace-files-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Workspace Tags API
  slug: postman-spotdraft-v2-1-workspace-tags-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2.1 Workspaces API
  slug: postman-spotdraft-v2-1-workspaces-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Activity API
  slug: postman-spotdraft-v2-contract-activity-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract APIs API
  slug: postman-spotdraft-v2-contract-apis-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Approvals API
  slug: postman-spotdraft-v2-contract-approvals-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Invitations API
  slug: postman-spotdraft-v2-contract-invitations-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Metadata Definitions API
  slug: postman-spotdraft-v2-contract-metadata-definitions-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Metadata Values API
  slug: postman-spotdraft-v2-contract-metadata-values-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Notes API
  slug: postman-spotdraft-v2-contract-notes-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Types API
  slug: postman-spotdraft-v2-contract-types-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Contract Versions API
  slug: postman-spotdraft-v2-contract-versions-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Counterparties API
  slug: postman-spotdraft-v2-counterparties-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Organizations API
  slug: postman-spotdraft-v2-organizations-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Recipients API
  slug: postman-spotdraft-v2-recipients-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Tasks and Reminders API
  slug: postman-spotdraft-v2-tasks-and-reminders-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Templates API
  slug: postman-spotdraft-v2-templates-api
- collection_type: postman
  name: SpotDraft V1 Contract APIs V2 Users API
  slug: postman-spotdraft-v2-users-api
- collection_type: open
  name: SpotDraft V1 Contract APIs API
  slug: open-spotdraft-v1-contract-apis-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V1 Emails API
  slug: open-spotdraft-v1-emails-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V1 Legal Intake API
  slug: open-spotdraft-v1-legal-intake-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V1 Native Integrations API
  slug: open-spotdraft-v1-native-integrations-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V1 Obligation Types API
  slug: open-spotdraft-v1-obligation-types-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V1 Templates API
  slug: open-spotdraft-v1-templates-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V1 Users API
  slug: open-spotdraft-v1-users-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V1 Webhooks API
  slug: open-spotdraft-v1-webhooks-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Analytics Query API
  slug: open-spotdraft-v2-1-analytics-query-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Clickwrap API
  slug: open-spotdraft-v2-1-clickwrap-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Activity API
  slug: open-spotdraft-v2-1-contract-activity-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract APIs API
  slug: open-spotdraft-v2-1-contract-apis-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Approvals API
  slug: open-spotdraft-v2-1-contract-approvals-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract External Metadata API
  slug: open-spotdraft-v2-1-contract-external-metadata-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Facets API
  slug: open-spotdraft-v2-1-contract-facets-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Invitations API
  slug: open-spotdraft-v2-1-contract-invitations-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Metadata Definitions API
  slug: open-spotdraft-v2-1-contract-metadata-definitions-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Metadata Values API
  slug: open-spotdraft-v2-1-contract-metadata-values-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Notes API
  slug: open-spotdraft-v2-1-contract-notes-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Obligations API
  slug: open-spotdraft-v2-1-contract-obligations-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Types API
  slug: open-spotdraft-v2-1-contract-types-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Contract Versions API
  slug: open-spotdraft-v2-1-contract-versions-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Counterparties API
  slug: open-spotdraft-v2-1-counterparties-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Organizations API
  slug: open-spotdraft-v2-1-organizations-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Recipients API
  slug: open-spotdraft-v2-1-recipients-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Sidebar API
  slug: open-spotdraft-v2-1-sidebar-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Tasks and Reminders API
  slug: open-spotdraft-v2-1-tasks-and-reminders-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Templates API
  slug: open-spotdraft-v2-1-templates-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Users API
  slug: open-spotdraft-v2-1-users-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Webhooks API
  slug: open-spotdraft-v2-1-webhooks-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Workspace Files API
  slug: open-spotdraft-v2-1-workspace-files-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Workspace Tags API
  slug: open-spotdraft-v2-1-workspace-tags-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2.1 Workspaces API
  slug: open-spotdraft-v2-1-workspaces-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Activity API
  slug: open-spotdraft-v2-contract-activity-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract APIs API
  slug: open-spotdraft-v2-contract-apis-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Approvals API
  slug: open-spotdraft-v2-contract-approvals-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Invitations API
  slug: open-spotdraft-v2-contract-invitations-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Metadata Definitions API
  slug: open-spotdraft-v2-contract-metadata-definitions-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Metadata Values API
  slug: open-spotdraft-v2-contract-metadata-values-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Notes API
  slug: open-spotdraft-v2-contract-notes-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Types API
  slug: open-spotdraft-v2-contract-types-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Contract Versions API
  slug: open-spotdraft-v2-contract-versions-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Counterparties API
  slug: open-spotdraft-v2-counterparties-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Organizations API
  slug: open-spotdraft-v2-organizations-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Recipients API
  slug: open-spotdraft-v2-recipients-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Tasks and Reminders API
  slug: open-spotdraft-v2-tasks-and-reminders-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Templates API
  slug: open-spotdraft-v2-templates-api
- collection_type: open
  name: SpotDraft V1 Contract APIs V2 Users API
  slug: open-spotdraft-v2-users-api
- collection_type: open
  name: SpotDraft API
  slug: open-spotdraft
common:
- group: commercial
  href: https://artifacts.apis.io/spotdraft/plans/spotdraft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spotdraft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spotdraft/rate-limits/spotdraft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spotdraft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spotdraft/finops/spotdraft-finops.yml
  title: ''
  type: FinOps
  url: finops/spotdraft-finops.yml
- group: other
  href: https://artifacts.apis.io/spotdraft/capabilities/spotdraft-capability-edges.yml
  title: SpotDraft Business Capability Map
  type: CapabilityMap
  url: capabilities/spotdraft-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spotdraft/overview
- group: agent
  href: https://artifacts.apis.io/spotdraft/agentic-access/spotdraft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spotdraft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spotdraft/security/spotdraft-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spotdraft-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spotdraft/security/spotdraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotdraft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spotdraft/authentication/spotdraft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spotdraft-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotdraft.com
- group: docs
  title: SpotDraft Public API Reference
  type: Documentation
  url: https://api.spotdraft.com/api/docs/
- group: operate
  title: ''
  type: Support
  url: https://support.spotdraft.com
- group: operate
  title: SpotDraft Knowledge Base
  type: Support
  url: https://help.spotdraft.com
- group: build
  title: ''
  type: Integrations
  url: https://www.spotdraft.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spotdraft.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.spotdraft.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.spotdraft.com
- group: company
  title: ''
  type: Blog
  url: https://www.spotdraft.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.spotdraft.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.spotdraft.com/careers
- group: auth
  title: ''
  type: Security
  url: https://www.spotdraft.com/security
- group: auth
  title: ''
  type: Trust
  url: https://www.spotdraft.com/trust-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spotdraft.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spotdraft.com/terms-of-service
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SpotDraft
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spotdraft
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/getspotdraft
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@spotdraft
- group: other
  href: https://artifacts.apis.io/spotdraft/privacy/spotdraft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spotdraft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spotdraft/compliance/spotdraft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spotdraft-compliance.yml
created: '2026-05-25'
description: SpotDraft is an AI-powered Contract Lifecycle Management (CLM) platform headquartered in Bangalore, India, with offices in San Francisco, New York, and London. The platform lets legal, sales, procurement, and operations teams create, negotiate, sign, store, and analyze contracts in one place. Core capabilities include conditional workflows and approval routing, collaborative Word-based negotiation, a searchable contract repository with granular access controls, embedded SpotDraft AI for metadata extraction and risk flagging, ESIGN/EIDAS-compliant e-signatures, Clickwrap agreements, obligation tracking, and analytics dashboards. SpotDraft serves 450+ companies and is recognized as a Leader in the IDC MarketScape for AI-enabled buy-side CLMs and a G2 Leader. The company exposes a documented Public API (OpenAPI 3.0.3) with versions v1, v2, and v2.1 covering contracts, templates, counterparties, approvals, workflows, clickwrap, webhooks, analytics, users, and organizations across
  four regional clusters (India, United States, European Union, Middle East). Webhooks notify external systems of contract lifecycle events in real time. Native integrations exist for Salesforce, HubSpot, Zoho, Slack, Microsoft Teams, Google Drive, Dropbox, Box, OneDrive, SharePoint, DocuSign, Okta, Jira, Coupa, Zapier, and Greenhouse.
examples:
- key_count: 2
  name: SpotDraft Create Contract Example
  slug: spotdraft-create-contract-example
- key_count: 2
  name: SpotDraft List Contracts Example
  slug: spotdraft-list-contracts-example
- key_count: 5
  name: SpotDraft Webhook Event Example
  slug: spotdraft-webhook-event-example
finops:
- has_sources: true
  method: derived
  name: SpotDraft Finops
  primary_unit: ''
  service_category: ''
  slug: spotdraft-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spotdraft.png
json_schemas:
- name: SpotDraft Clickwrap
  property_count: 0
  slug: spotdraft-clickwrap
- name: SpotDraft Contract
  property_count: 10
  slug: spotdraft-contract
- name: SpotDraft ContractType
  property_count: 0
  slug: spotdraft-contracttype
- name: SpotDraft Counterparty
  property_count: 7
  slug: spotdraft-counterparty
- name: SpotDraft Organization
  property_count: 11
  slug: spotdraft-organization
- name: SpotDraft User
  property_count: 7
  slug: spotdraft-user
jsonld:
- class_count: 43
  name: Spotdraft Context
  property_count: 0
  slug: spotdraft-context
layout: provider
modified: '2026-05-25'
name: SpotDraft
nav: Providers
network: true
overview: 'SpotDraft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including V1 Contract APIs API, V1 Emails API, V1 Legal Intake API, and 45 more. Tagged areas include Contract Lifecycle Management, Contracts, Legal Tech, E-Signature, and Clickwrap.


  The SpotDraft catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SpotDraft''s developer surface includes authentication, documentation, support, pricing, signup flow, engineering blog, GitHub presence, and 23 more developer resources.'
plans:
- name: SpotDraft Plans Pricing
  plan_count: 0
  slug: spotdraft-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: SpotDraft Rate Limits
  slug: spotdraft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SpotDraft — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spotdraft-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SpotDraft API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 5
  slug: spotdraft-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 42.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.47
  coverage:
    artifact_dirs: 28
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 62.3
    developer_ergonomics: 29.1
    discoverability: 75.0
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 48
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/spotdraft/spotdraft-2026-06-20T194352.png
security:
- kind: authentication
  name: SpotDraft Authentication
  slug: spotdraft-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: SpotDraft Domain Security
  slug: spotdraft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SpotDraft Trust Center
  slug: spotdraft-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR, FIPS 140
slug: spotdraft
tags:
- Contract Lifecycle Management
- Contracts
- Legal Tech
- E-Signature
- Clickwrap
- Workflows
- Approvals
- Negotiation
- Templates
- Counterparties
- Obligations
- Analytics
- Webhook
- Artificial Intelligence
- Software-as-a-Service
- Bangalore
website: https://www.spotdraft.com
---
