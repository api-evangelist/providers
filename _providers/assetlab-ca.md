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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 287
  human_in_the_loop: 0
  name: AssetLab Agentic Access
  operation_count: 501
  slug: assetlab-ca-agentic-access
  summary_line: 501 operations · 287 acting
api_count: 1
apis:
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Asset Betterments API from AssetLab — 2 operation(s) for asset betterments.
  name: AssetLab Asset Betterments API
  slug: assetlab-ca-asset-betterments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Comments and notes on assets
  name: AssetLab Asset Comments API
  slug: assetlab-ca-asset-comments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Point-in-time condition assessments recorded against assets (condition history + CRV)
  name: AssetLab Asset Condition Assessments API
  slug: assetlab-ca-asset-condition-assessments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Cost records linked to assets
  name: AssetLab Asset Costs API
  slug: assetlab-ca-asset-costs-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Documents attached to assets (O&M manuals, warranties, specs, etc.)
  name: AssetLab Asset Documents API
  slug: assetlab-ca-asset-documents-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Asset Lifecycle Events API from AssetLab — 2 operation(s) for asset lifecycle events.
  name: AssetLab Asset Lifecycle Events API
  slug: assetlab-ca-asset-lifecycle-events-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Lifecycle replacement planning for assets
  name: AssetLab Asset Replacement Plans API
  slug: assetlab-ca-asset-replacement-plans-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Risk assessment history for assets
  name: AssetLab Asset Risk History API
  slug: assetlab-ca-asset-risk-history-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Lifecycle states for assets (e.g. Active, Inactive, Decommissioned)
  name: AssetLab Asset Statuses API
  slug: assetlab-ca-asset-statuses-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Groups that organize asset types into logical categories
  name: AssetLab Asset Type Groups API
  slug: assetlab-ca-asset-type-groups-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Asset type classifications
  name: AssetLab Asset Types API
  slug: assetlab-ca-asset-types-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Equipment and asset records
  name: AssetLab Assets API
  slug: assetlab-ca-assets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: File attachments linked to work orders, work requests, PM schedules, or PM templates
  name: AssetLab Attachments API
  slug: assetlab-ca-attachments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Annual funding budgets
  name: AssetLab Budgets API
  slug: assetlab-ca-budgets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Building type classifications
  name: AssetLab Building Types API
  slug: assetlab-ca-building-types-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Buildings within sites
  name: AssetLab Buildings API
  slug: assetlab-ca-buildings-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Bulk Operations API from AssetLab — 1 operation(s) for bulk operations.
  name: AssetLab Bulk Operations API
  slug: assetlab-ca-bulk-operations-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Change order management for projects
  name: AssetLab Change Orders API
  slug: assetlab-ca-change-orders-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Regulatory compliance items
  name: AssetLab Compliance API
  slug: assetlab-ca-compliance-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Compliance check completion records
  name: AssetLab Compliance Records API
  slug: assetlab-ca-compliance-records-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Documents attached to contracts
  name: AssetLab Contract Documents API
  slug: assetlab-ca-contract-documents-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Contract-to-site coverage mappings
  name: AssetLab Contract Sites API
  slug: assetlab-ca-contract-sites-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Vendor service contracts
  name: AssetLab Contracts API
  slug: assetlab-ca-contracts-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Cost categorization for financial tracking
  name: AssetLab Cost Categories API
  slug: assetlab-ca-cost-categories-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Per-tier overrides of the multiplier that tightens or relaxes LoS targets (defaults 0.6 / 0.8 / 1.0 / 1.4)
  name: AssetLab Criticality Modifiers API
  slug: assetlab-ca-criticality-modifiers-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Custom Fields API from AssetLab — 4 operation(s) for custom fields.
  name: AssetLab Custom Fields API
  slug: assetlab-ca-custom-fields-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Aggregated statistics
  name: AssetLab Dashboard API
  slug: assetlab-ca-dashboard-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Monthly aggregate dashboard snapshots
  name: AssetLab Dashboard Snapshots API
  slug: assetlab-ca-dashboard-snapshots-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Expense records linked to work orders and assets
  name: AssetLab Expenses API
  slug: assetlab-ca-expenses-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Form templates, items, and read-only inspection/checklist responses
  name: AssetLab Forms API
  slug: assetlab-ca-forms-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Infrastructure Asset Comments API from AssetLab — 2 operation(s) for infrastructure asset comments.
  name: AssetLab Infrastructure Asset Comments API
  slug: assetlab-ca-infrastructure-asset-comments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Infrastructure Asset Costs API from AssetLab — 2 operation(s) for infrastructure asset costs.
  name: AssetLab Infrastructure Asset Costs API
  slug: assetlab-ca-infrastructure-asset-costs-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Infrastructure Asset Documents API from AssetLab — 2 operation(s) for infrastructure asset documents.
  name: AssetLab Infrastructure Asset Documents API
  slug: assetlab-ca-infrastructure-asset-documents-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Inspections recorded against infrastructure features
  name: AssetLab Infrastructure Asset Inspections API
  slug: assetlab-ca-infrastructure-asset-inspections-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Infrastructure Asset Parts API from AssetLab — 2 operation(s) for infrastructure asset parts.
  name: AssetLab Infrastructure Asset Parts API
  slug: assetlab-ca-infrastructure-asset-parts-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Infrastructure Asset Risk History API from AssetLab — 2 operation(s) for infrastructure asset risk history.
  name: AssetLab Infrastructure Asset Risk History API
  slug: assetlab-ca-infrastructure-asset-risk-history-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Infrastructure features (segments and nodes) with GeoJSON geometry
  name: AssetLab Infrastructure Assets API
  slug: assetlab-ca-infrastructure-assets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Catalog of feature classes (water_main, sewer_gravity, pavement). Addressed by `code`, not UUID.
  name: AssetLab Infrastructure Feature Classes API
  slug: assetlab-ca-infrastructure-feature-classes-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Lifecycle strategy events keyed on class/material/diameter scopes; the events of one scope are its strategy
  name: AssetLab Infrastructure Lifecycle Events API
  slug: assetlab-ca-infrastructure-lifecycle-events-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Technical level of service target per infrastructure feature class and metric; each network is held to a version adjusted by its criticality
  name: AssetLab Infrastructure LoS Targets API
  slug: assetlab-ca-infrastructure-los-targets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Named groupings of features bound to one feature class
  name: AssetLab Infrastructure Networks API
  slug: assetlab-ca-infrastructure-networks-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Infrastructure Zones API from AssetLab — 2 operation(s) for infrastructure zones.
  name: AssetLab Infrastructure Zones API
  slug: assetlab-ca-infrastructure-zones-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Project and work order invoices
  name: AssetLab Invoices API
  slug: assetlab-ca-invoices-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Location type classifications
  name: AssetLab Location Types API
  slug: assetlab-ca-location-types-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Rooms and areas within buildings
  name: AssetLab Locations API
  slug: assetlab-ca-locations-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Advisory statements shown when a technical LoS target is breached; nothing is sent
  name: AssetLab LoS Consequences API
  slug: assetlab-ca-los-consequences-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Time-series recorded values for LoS measures
  name: AssetLab LoS Measurements API
  slug: assetlab-ca-los-measurements-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Level of Service measures — community or technical metrics tracked within a service area
  name: AssetLab LoS Measures API
  slug: assetlab-ca-los-measures-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Proposed level of service for a LoS measure in one future year (O. Reg. 588/17 s. 6(1))
  name: AssetLab LoS Proposed Targets API
  slug: assetlab-ca-los-proposed-targets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Read-only monthly readings of technical LoS status, one per tracked pair and metric
  name: AssetLab LoS Status Snapshots API
  slug: assetlab-ca-los-status-snapshots-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Audit trail of target value changes for LoS measures, recorded from 2026-09-20 onward
  name: AssetLab LoS Targets History API
  slug: assetlab-ca-los-targets-history-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Equipment manufacturers
  name: AssetLab Manufacturers API
  slug: assetlab-ca-manufacturers-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Part categorization
  name: AssetLab Part Categories API
  slug: assetlab-ca-part-categories-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Spare parts and inventory
  name: AssetLab Parts API
  slug: assetlab-ca-parts-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Preventive maintenance schedules
  name: AssetLab PM Schedules API
  slug: assetlab-ca-pm-schedules-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Reusable preventive maintenance templates
  name: AssetLab PM Templates API
  slug: assetlab-ca-pm-templates-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Assets API from AssetLab — 2 operation(s) for project assets.
  name: AssetLab Project Assets API
  slug: assetlab-ca-project-assets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Project budget line items
  name: AssetLab Project Budget Items API
  slug: assetlab-ca-project-budget-items-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Buildings API from AssetLab — 2 operation(s) for project buildings.
  name: AssetLab Project Buildings API
  slug: assetlab-ca-project-buildings-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Comments and discussions on projects
  name: AssetLab Project Comments API
  slug: assetlab-ca-project-comments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Cost Snapshots API from AssetLab — 2 operation(s) for project cost snapshots.
  name: AssetLab Project Cost Snapshots API
  slug: assetlab-ca-project-cost-snapshots-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Reusable folder structure templates for project documents
  name: AssetLab Project Document Folder Templates API
  slug: assetlab-ca-project-document-folder-templates-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Documents attached to projects
  name: AssetLab Project Documents API
  slug: assetlab-ca-project-documents-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Infrastructure Assets API from AssetLab — 2 operation(s) for project infrastructure assets.
  name: AssetLab Project Infrastructure Assets API
  slug: assetlab-ca-project-infrastructure-assets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Locations API from AssetLab — 2 operation(s) for project locations.
  name: AssetLab Project Locations API
  slug: assetlab-ca-project-locations-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Project milestone tracking
  name: AssetLab Project Milestones API
  slug: assetlab-ca-project-milestones-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Tenant-configurable project phase definitions (e.g. Planning, Design, Execution)
  name: AssetLab Project Phase Categories API
  slug: assetlab-ca-project-phase-categories-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Project phase management
  name: AssetLab Project Phases API
  slug: assetlab-ca-project-phases-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Project risk register with probability, impact, and mitigation tracking
  name: AssetLab Project Risks API
  slug: assetlab-ca-project-risks-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Sites API from AssetLab — 2 operation(s) for project sites.
  name: AssetLab Project Sites API
  slug: assetlab-ca-project-sites-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project System Classes API from AssetLab — 2 operation(s) for project system classes.
  name: AssetLab Project System Classes API
  slug: assetlab-ca-project-system-classes-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project System Groups API from AssetLab — 2 operation(s) for project system groups.
  name: AssetLab Project System Groups API
  slug: assetlab-ca-project-system-groups-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Systems API from AssetLab — 2 operation(s) for project systems.
  name: AssetLab Project Systems API
  slug: assetlab-ca-project-systems-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Task Dependencies API from AssetLab — 2 operation(s) for project task dependencies.
  name: AssetLab Project Task Dependencies API
  slug: assetlab-ca-project-task-dependencies-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Project task breakdown structure
  name: AssetLab Project Tasks API
  slug: assetlab-ca-project-tasks-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Team Members API from AssetLab — 2 operation(s) for project team members.
  name: AssetLab Project Team Members API
  slug: assetlab-ca-project-team-members-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Time tracking for project tasks
  name: AssetLab Project Time Entries API
  slug: assetlab-ca-project-time-entries-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Project Updates API from AssetLab — 2 operation(s) for project updates.
  name: AssetLab Project Updates API
  slug: assetlab-ca-project-updates-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Capital projects and renovations
  name: AssetLab Projects API
  slug: assetlab-ca-projects-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Purchase orders for procurement
  name: AssetLab Purchase Orders API
  slug: assetlab-ca-purchase-orders-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Junction linking service areas to specific sites (optional scoping)
  name: AssetLab Service Area Sites API
  slug: assetlab-ca-service-area-sites-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Junction linking service areas to the system classes they cover
  name: AssetLab Service Area System Classes API
  slug: assetlab-ca-service-area-system-classes-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Level of Service groupings that scope system classes and sites for measuring service delivery performance
  name: AssetLab Service Areas API
  slug: assetlab-ca-service-areas-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Facility Condition Index history for sites
  name: AssetLab Site FCI History API
  slug: assetlab-ca-site-fci-history-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Physical site locations
  name: AssetLab Sites API
  slug: assetlab-ca-sites-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Asset classification — system classes (top-level)
  name: AssetLab System Classes API
  slug: assetlab-ca-system-classes-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Asset classification — system groups
  name: AssetLab System Groups API
  slug: assetlab-ca-system-groups-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Technical level of service target per system and metric; each building is held to a version adjusted by its criticality
  name: AssetLab System LoS Targets API
  slug: assetlab-ca-system-los-targets-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Asset classification — systems
  name: AssetLab Systems API
  slug: assetlab-ca-systems-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Generate signed upload URLs for file storage
  name: AssetLab Upload URLs API
  slug: assetlab-ca-upload-urls-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Users API from AssetLab — 2 operation(s) for users.
  name: AssetLab Users API
  slug: assetlab-ca-users-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Vendor-to-site service mappings
  name: AssetLab Vendor Site Assignments API
  slug: assetlab-ca-vendor-site-assignments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Vendor and supplier records
  name: AssetLab Vendors API
  slug: assetlab-ca-vendors-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Webhooks API from AssetLab — 0 operation(s) for webhooks.
  name: AssetLab Webhooks API
  slug: assetlab-ca-webhooks-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Work order categorization
  name: AssetLab Work Categories API
  slug: assetlab-ca-work-categories-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Comments and notes on work orders
  name: AssetLab Work Order Comments API
  slug: assetlab-ca-work-order-comments-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Work orders on a technician's calendar; stop_order rows form the day plan
  name: AssetLab Work Order Schedules API
  slug: assetlab-ca-work-order-schedules-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Corrective, preventive, and emergency work orders
  name: AssetLab Work Orders API
  slug: assetlab-ca-work-orders-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: Work requests from requesters
  name: AssetLab Work Requests API
  slug: assetlab-ca-work-requests-api
- baseURL: https://ksirnjovowpvamgcnapt.supabase.co/functions/v1/api-gateway/v1
  baseurl_source: declared
  description: The Floor Plans API from AssetLab — 6 operation(s) for floor plans.
  name: AssetLab Floor Plans API
  slug: assetlab-ca-floor-plans-api
artifact_total: 176
asyncapis:
- description: ''
  name: Assetlab Ca Webhooks
  slug: assetlab-ca-webhooks
common:
- group: other
  href: https://artifacts.apis.io/assetlab-ca/capabilities/assetlab-ca-capability-edges.yml
  title: AssetLab Business Capability Map
  type: CapabilityMap
  url: capabilities/assetlab-ca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/assetlab-ca/agentic-access/assetlab-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assetlab-ca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/assetlab-ca/rules/assetlab-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/assetlab-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/assetlab-ca/json-ld/assetlab-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/assetlab-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/assetlab-ca/vocabulary/assetlab-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/assetlab-ca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/assetlab-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/assetlab-ca/asyncapi/assetlab-ca-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/assetlab-ca-webhooks.yml
- group: design
  href: https://artifacts.apis.io/assetlab-ca/data-model/assetlab-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assetlab-ca-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://assetlab.ca/trust
- group: auth
  title: ''
  type: Security
  url: https://app.assetlab.ca/docs/manage/security#reporting-a-vulnerability
- group: auth
  href: https://artifacts.apis.io/assetlab-ca/authentication/assetlab-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assetlab-ca-authentication.yml
- group: design
  href: https://artifacts.apis.io/assetlab-ca/errors/assetlab-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assetlab-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assetlab-ca/conformance/assetlab-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assetlab-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/assetlab-ca/llms/assetlab-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assetlab-ca-llms.txt
- group: build
  href: https://artifacts.apis.io/assetlab-ca/mcp/assetlab-ca-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/assetlab-ca-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/assetlab-ca/mcp/assetlab-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/assetlab-ca-mcp.yml
- group: auth
  href: https://artifacts.apis.io/assetlab-ca/well-known/assetlab-ca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assetlab-ca-security.txt
- group: auth
  href: https://artifacts.apis.io/assetlab-ca/well-known/assetlab-ca-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assetlab-ca-app-security.txt
- group: agent
  href: https://artifacts.apis.io/assetlab-ca/well-known/assetlab-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assetlab-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/assetlab-ca/hosts/assetlab-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assetlab-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/assetlab-ca/vendors/assetlab-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assetlab-ca-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.assetlab.ca
- group: company
  title: ''
  type: Newsroom
  url: https://assetlab.ca/discover/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.assetlab.ca/docs/start/whats-new
- group: auth
  href: https://artifacts.apis.io/assetlab-ca/security/assetlab-ca-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/assetlab-ca-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/assetlab-ca/security/assetlab-ca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assetlab-ca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/assetlab-ca/security/assetlab-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assetlab-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assetlab.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://assetlab.ca/developers
- group: docs
  title: ''
  type: Documentation
  url: https://assetlab.ca/developers
- group: docs
  title: ''
  type: APIReference
  url: https://assetlab.ca/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://assetlab.ca/demo
- group: operate
  title: ''
  type: Support
  url: https://assetlab.ca/support
- group: company
  title: ''
  type: Blog
  url: https://assetlab.ca/discover/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://assetlab.ca/pricing
- group: start
  title: ''
  type: SignUp
  url: https://assetlab.ca/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assetlab.ca/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assetlab.ca/privacy
- group: commercial
  href: https://artifacts.apis.io/assetlab-ca/terms/assetlab-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assetlab-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assetlab-ca/privacy/assetlab-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assetlab-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assetlab-ca/compliance/assetlab-ca-compliance.yml
  title: ''
  type: Attestations
  url: compliance/assetlab-ca-compliance.yml
- group: other
  href: https://artifacts.apis.io/assetlab-ca/eligibility/assetlab-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assetlab-ca-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assetlab-ca/ai-preferences/assetlab-ca-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assetlab-ca-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assetlab-ca/data-license/assetlab-ca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assetlab-ca-data-license.yml
created: '2026-11-01'
description: AssetLab is a Vancouver‑based CMMS and asset management platform that unifies computer‑maintenance‑management, capital planning, and operational workflows into a single Canadian SaaS solution. Built by an asset manager who experienced spreadsheet chaos, AssetLab provides condition scoring, risk rating, and financial tracking for facilities ranging from rooftop units to underground sewer mains. The platform enables teams to view the same numbers for both operational and funding perspectives, reducing manual data copying and improving maintenance scheduling, budgeting, and compliance.
image: https://assetlab.ca/api/og?title=CMMS%20%26%20Asset%20Management%20Platform&sub=Work%20orders%2C%20preventive%20maintenance%2C%20and%2020-year%20capital%20planning%20-%20built%20in%20Canada.
json_schemas:
- name: AssetBettermentCreate
  property_count: 9
  slug: assetlab-ca-asset-betterment-create
- name: AssetBetterment
  property_count: 13
  slug: assetlab-ca-asset-betterment
- name: AssetBettermentUpdate
  property_count: 4
  slug: assetlab-ca-asset-betterment-update
- name: AssetCommentCreate
  property_count: 2
  slug: assetlab-ca-asset-comment-create
- name: AssetComment
  property_count: 7
  slug: assetlab-ca-asset-comment
- name: AssetCommentUpdate
  property_count: 1
  slug: assetlab-ca-asset-comment-update
- name: AssetConditionAssessmentCreate
  property_count: 9
  slug: assetlab-ca-asset-condition-assessment-create
- name: AssetConditionAssessment
  property_count: 15
  slug: assetlab-ca-asset-condition-assessment
- name: AssetConditionAssessmentUpdate
  property_count: 8
  slug: assetlab-ca-asset-condition-assessment-update
- name: AssetCostCreate
  property_count: 13
  slug: assetlab-ca-asset-cost-create
- name: AssetCost
  property_count: 21
  slug: assetlab-ca-asset-cost
- name: AssetCostUpdate
  property_count: 12
  slug: assetlab-ca-asset-cost-update
- name: AssetCreate
  property_count: 39
  slug: assetlab-ca-asset-create
- name: AssetDocumentCreate
  property_count: 8
  slug: assetlab-ca-asset-document-create
- name: AssetDocument
  property_count: 11
  slug: assetlab-ca-asset-document
- name: AssetDocumentUpdate
  property_count: 8
  slug: assetlab-ca-asset-document-update
- name: AssetLifecycleEventCreate
  property_count: 18
  slug: assetlab-ca-asset-lifecycle-event-create
- name: AssetLifecycleEvent
  property_count: 22
  slug: assetlab-ca-asset-lifecycle-event
- name: AssetLifecycleEventUpdate
  property_count: 18
  slug: assetlab-ca-asset-lifecycle-event-update
- name: AssetReplacementPlanCreate
  property_count: 9
  slug: assetlab-ca-asset-replacement-plan-create
- name: AssetReplacementPlan
  property_count: 13
  slug: assetlab-ca-asset-replacement-plan
- name: AssetReplacementPlanUpdate
  property_count: 7
  slug: assetlab-ca-asset-replacement-plan-update
- name: AssetRiskHistory
  property_count: 13
  slug: assetlab-ca-asset-risk-history
- name: Asset
  property_count: 53
  slug: assetlab-ca-asset
- name: AssetStatusCreate
  property_count: 4
  slug: assetlab-ca-asset-status-create
- name: AssetStatus
  property_count: 8
  slug: assetlab-ca-asset-status
- name: AssetStatusUpdate
  property_count: 4
  slug: assetlab-ca-asset-status-update
- name: AssetTypeCreate
  property_count: 3
  slug: assetlab-ca-asset-type-create
- name: AssetTypeGroupCreate
  property_count: 3
  slug: assetlab-ca-asset-type-group-create
- name: AssetTypeGroup
  property_count: 6
  slug: assetlab-ca-asset-type-group
- name: AssetTypeGroupUpdate
  property_count: 3
  slug: assetlab-ca-asset-type-group-update
- name: AssetType
  property_count: 7
  slug: assetlab-ca-asset-type
- name: AssetTypeUpdate
  property_count: 3
  slug: assetlab-ca-asset-type-update
- name: AssetUpdate
  property_count: 39
  slug: assetlab-ca-asset-update
- name: AttachmentCreate
  property_count: 10
  slug: assetlab-ca-attachment-create
- name: Attachment
  property_count: 12
  slug: assetlab-ca-attachment
- name: AttachmentUpdate
  property_count: 10
  slug: assetlab-ca-attachment-update
- name: BudgetCreate
  property_count: 7
  slug: assetlab-ca-budget-create
- name: Budget
  property_count: 12
  slug: assetlab-ca-budget
- name: BudgetUpdate
  property_count: 7
  slug: assetlab-ca-budget-update
- name: BuildingCreate
  property_count: 9
  slug: assetlab-ca-building-create
- name: Building
  property_count: 14
  slug: assetlab-ca-building
- name: BuildingTypeCreate
  property_count: 2
  slug: assetlab-ca-building-type-create
- name: BuildingType
  property_count: 5
  slug: assetlab-ca-building-type
- name: BuildingTypeUpdate
  property_count: 2
  slug: assetlab-ca-building-type-update
- name: BuildingUpdate
  property_count: 9
  slug: assetlab-ca-building-update
- name: BulkResponse
  property_count: 2
  slug: assetlab-ca-bulk-response
- name: ChangeOrderCreate
  property_count: 9
  slug: assetlab-ca-change-order-create
- name: ChangeOrder
  property_count: 15
  slug: assetlab-ca-change-order
- name: ChangeOrderUpdate
  property_count: 9
  slug: assetlab-ca-change-order-update
- name: ComplianceItemCreate
  property_count: 6
  slug: assetlab-ca-compliance-item-create
- name: ComplianceItem
  property_count: 10
  slug: assetlab-ca-compliance-item
- name: ComplianceItemUpdate
  property_count: 6
  slug: assetlab-ca-compliance-item-update
- name: CompliancePmScheduleCreate
  property_count: 4
  slug: assetlab-ca-compliance-pm-schedule-create
- name: CompliancePmSchedule
  property_count: 6
  slug: assetlab-ca-compliance-pm-schedule
- name: CompliancePmScheduleUpdate
  property_count: 2
  slug: assetlab-ca-compliance-pm-schedule-update
- name: ComplianceRecordCreate
  property_count: 7
  slug: assetlab-ca-compliance-record-create
- name: ComplianceRecord
  property_count: 9
  slug: assetlab-ca-compliance-record
- name: ComplianceRecordUpdate
  property_count: 4
  slug: assetlab-ca-compliance-record-update
- name: ContractDocumentCreate
  property_count: 6
  slug: assetlab-ca-contract-document-create
- name: ContractDocument
  property_count: 8
  slug: assetlab-ca-contract-document
- name: ContractDocumentUpdate
  property_count: 6
  slug: assetlab-ca-contract-document-update
- name: InfrastructureAssetCreate
  property_count: 56
  slug: assetlab-ca-infrastructure-asset-create
- name: InfrastructureAsset
  property_count: 65
  slug: assetlab-ca-infrastructure-asset
- name: InfrastructureAssetUpdate
  property_count: 54
  slug: assetlab-ca-infrastructure-asset-update
- name: Pagination
  property_count: 4
  slug: assetlab-ca-pagination
jsonld:
- class_count: 120
  name: Assetlab Ca Context
  property_count: 350
  slug: assetlab-ca-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.assetlab.ca requiring an API key.
  name: AssetLab MCP Server
  slug: assetlab-ca-mcp-yml
modified: '2026-11-01'
name: AssetLab
nav: Providers
network: true
overview: 'AssetLab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 100 APIs, including Asset Betterments API, Asset Comments API, Asset Condition Assessments API, and 97 more. Tagged areas include CMMS, Asset Management, Facilities, Canada, and Software-as-a-Service.


  The AssetLab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AssetLab''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 37 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AssetLab API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 13
  slug: assetlab-ca-rules
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.73
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 80.5
    developer_ergonomics: 62.1
    discoverability: 86.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 100
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/assetlab-ca/assetlab-ca-2026-12-08T193044.png
security:
- kind: authentication
  name: AssetLab Authentication
  slug: assetlab-ca-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AssetLab Domain Security
  slug: assetlab-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AssetLab Vulnerability Disclosure
  slug: assetlab-ca-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AssetLab Trust Center
  slug: assetlab-ca-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 1
skills:
- name: list-work-orders
  slug: assetlab-ca-list-work-orders
  url: https://artifacts.apis.io/assetlab-ca/skills/assetlab-ca-list-work-orders.md
slug: assetlab-ca
tags:
- CMMS
- Asset Management
- Facilities
- Canada
- Software-as-a-Service
website: https://assetlab.ca/
---
