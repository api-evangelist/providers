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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 208
  human_in_the_loop: 20
  name: Fianu Labs Agentic Access
  operation_count: 434
  slug: fianu-labs-agentic-access
  summary_line: 434 operations · 208 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Logical Assets represent user-defined asset groupings that are not directly tied to a source system. Logical Assets can be enriched with custom properties and labels. </p> </detail>
  name: Fianu Labs Abstract Assets API
  slug: fianu-labs-abstract-assets-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Access tokens are required to authenticate and authorize requests to the Fianu API. The token is obtained via OAuth2 Client Credentials Grant and must be included in API requests as a Bea
  name: Fianu Labs Access Tokens API
  slug: fianu-labs-access-tokens-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu user accounts and registration. </p> </detail>
  name: Fianu Labs Accounts API
  slug: fianu-labs-accounts-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The agent API from Fianu Labs, for agent.
  name: Fianu Labs Agent API
  slug: fianu-labs-agent-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The appendix API from Fianu Labs, for appendix.
  name: Fianu Labs Appendix API
  slug: fianu-labs-appendix-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The Assets API from Fianu Labs, for assets.
  name: Fianu Labs Assets API
  slug: fianu-labs-assets-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The audit API from Fianu Labs, for audit.
  name: Fianu Labs Audit API
  slug: fianu-labs-audit-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The billing API from Fianu Labs, for billing.
  name: Fianu Labs Billing API
  slug: fianu-labs-billing-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The catalog API from Fianu Labs, for catalog.
  name: Fianu Labs Catalog API
  slug: fianu-labs-catalog-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The classes API from Fianu Labs, for classes.
  name: Fianu Labs Classes API
  slug: fianu-labs-classes-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Collections contain one or many Controls that share a common interest or ownership (e.g., Security, Quality, etc.). Controls are assigned to Domains through their Collections. Controls ca
  name: Fianu Labs Collections API
  slug: fianu-labs-collections-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The commits API from Fianu Labs, for commits.
  name: Fianu Labs Commits API
  slug: fianu-labs-commits-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The Console API from Fianu Labs, for console.
  name: Fianu Labs Console API
  slug: fianu-labs-console-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The control_groups API from Fianu Labs, for control_groups.
  name: Fianu Labs Control Groups API
  slug: fianu-labs-control-groups-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> A Control expresses a fundamental requirement within an organization. Controls define the what and how of a requirement and are designed to reflect everything from formal policy to best p
  name: Fianu Labs Controls API
  slug: fianu-labs-controls-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Deployments API Module </p> </detail>
  name: Fianu Labs Deployments API
  slug: fianu-labs-deployments-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Domains are the broadest category for organizing Controls and are intended to group Controls and Collections based on business or technical use cases (e.g., Web Service, iOS/Android, Depl
  name: Fianu Labs Domains API
  slug: fianu-labs-domains-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The entities API from Fianu Labs, for entities.
  name: Fianu Labs Entities API
  slug: fianu-labs-entities-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Environments API module. </p> </detail>
  name: Fianu Labs Environments API
  slug: fianu-labs-environments-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Evidence evaluation and transformation endpoints. </p> </detail>
  name: Fianu Labs Evaluation API
  slug: fianu-labs-evaluation-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Evidence Events API module. </p> </detail>
  name: Fianu Labs Events API
  slug: fianu-labs-events-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The Evidence API from Fianu Labs, for evidence.
  name: Fianu Labs Evidence API
  slug: fianu-labs-evidence-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The findings API from Fianu Labs, for findings.
  name: Fianu Labs Findings API
  slug: fianu-labs-findings-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The forms API from Fianu Labs, for forms.
  name: Fianu Labs Forms API
  slug: fianu-labs-forms-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> A Gate is a collection of Controls selected to Enforce or Check compliance. </p> </detail>
  name: Fianu Labs Gates API
  slug: fianu-labs-gates-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> A set of API endpoints to check the compliance of Fianu Controls at any stage of the pipeline. A prerequisite to this is defining all Gates (control of controls) through the Fianu Console
  name: Fianu Labs Gating Check API
  slug: fianu-labs-gating-check-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> A set of API endpoints to enforce the compliance of Fianu Controls at any stage of the pipeline. A prerequisite to this is defining all Gates (control of controls) through the Fianu Conso
  name: Fianu Labs Gating Enforce API
  slug: fianu-labs-gating-enforce-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The github API from Fianu Labs, for github.
  name: Fianu Labs GitHub API
  slug: fianu-labs-github-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The groups API from Fianu Labs, for groups.
  name: Fianu Labs Groups API
  slug: fianu-labs-groups-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Indexes are saved, dynamically-evaluated groupings of assets. Each index defines CEL expressions over an asset type; membership is materialized asynchronously by the indexes worker and re
  name: Fianu Labs Indexes API
  slug: fianu-labs-indexes-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The instance_domains API from Fianu Labs, for instance_domains.
  name: Fianu Labs Instance Domains API
  slug: fianu-labs-instance-domains-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Instances API module. </p> </detail>
  name: Fianu Labs Instances API
  slug: fianu-labs-instances-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The integrations API from Fianu Labs, for integrations.
  name: Fianu Labs Integrations API
  slug: fianu-labs-integrations-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Accounts API module. </p> </detail>
  name: Fianu Labs Inventory API
  slug: fianu-labs-inventory-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Inventory Compliance API module. </p> </detail>
  name: Fianu Labs Inventory Compliance API
  slug: fianu-labs-inventory-compliance-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The landscape API from Fianu Labs, for landscape.
  name: Fianu Labs Landscape API
  slug: fianu-labs-landscape-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Signature verification through the Sigstore Rekor ledger. </p> </detail>
  name: Fianu Labs Ledger API
  slug: fianu-labs-ledger-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Evidence Metrics API Module. </p> </detail>
  name: Fianu Labs Metrics API
  slug: fianu-labs-metrics-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Modules represent individual software components that can be grouped under Applications. </p> </detail>
  name: Fianu Labs Modules API
  slug: fianu-labs-modules-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Notes represent a single piece of evidence. The following routes allow you to attach specific Metadata to the Note for reporting and compliance enforcement. </p> </detail>
  name: Fianu Labs Notes API
  slug: fianu-labs-notes-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu emits a notification whenever an event in the software development lifecycle crosses a threshold someone asked to hear about — an attestation failure, a policy transition, a gate ou
  name: Fianu Labs Notifications API
  slug: fianu-labs-notifications-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The orchestrations API from Fianu Labs, for orchestrations.
  name: Fianu Labs Orchestrations API
  slug: fianu-labs-orchestrations-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The permissions API from Fianu Labs, for permissions.
  name: Fianu Labs Permissions API
  slug: fianu-labs-permissions-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The pipelines API from Fianu Labs, for pipelines.
  name: Fianu Labs Pipelines API
  slug: fianu-labs-pipelines-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Platform Types API module. </p> </detail>
  name: Fianu Labs Platform Types API
  slug: fianu-labs-platform-types-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Platforms API module. </p> </detail>
  name: Fianu Labs Platforms API
  slug: fianu-labs-platforms-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Plugins API module. </p> </detail>
  name: Fianu Labs Plugins API
  slug: fianu-labs-plugins-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The pods API from Fianu Labs, for pods.
  name: Fianu Labs Pods API
  slug: fianu-labs-pods-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Policies instantiate a given Control with values and thresholds that determine what constitutes “pass” or “fail.” Assets belong to Policies and can be filtered according to criteria. </p>
  name: Fianu Labs Policies API
  slug: fianu-labs-policies-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The policy_exceptions API from Fianu Labs, for policy_exceptions.
  name: Fianu Labs Policy Exceptions API
  slug: fianu-labs-policy-exceptions-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The releases API from Fianu Labs, for releases.
  name: Fianu Labs Releases API
  slug: fianu-labs-releases-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The reporting-catalog API from Fianu Labs, for reporting-catalog.
  name: Fianu Labs Reporting Catalog API
  slug: fianu-labs-reporting-catalog-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The reports API from Fianu Labs, for reports.
  name: Fianu Labs Reports API
  slug: fianu-labs-reports-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The repositories API from Fianu Labs, for repositories.
  name: Fianu Labs Repositories API
  slug: fianu-labs-repositories-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The rules API from Fianu Labs, for rules.
  name: Fianu Labs Rules API
  slug: fianu-labs-rules-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The service-accounts API from Fianu Labs, for service-accounts.
  name: Fianu Labs Service Accounts API
  slug: fianu-labs-service-accounts-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Manager global server settings for a Fianu instance. </p> </detail>
  name: Fianu Labs Settings API
  slug: fianu-labs-settings-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Signature verification for evidence integrity. </p> </detail>
  name: Fianu Labs Signatures API
  slug: fianu-labs-signatures-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Sources function like message queues for Fianu notes that can be subscribed too. These queues are produced by plugins, controls, and tools. </p> </detail>
  name: Fianu Labs Sources API
  slug: fianu-labs-sources-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Inventory statistics and analytics. </p> </detail>
  name: Fianu Labs Statistics API
  slug: fianu-labs-statistics-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Accounts API module. </p> </detail>
  name: Fianu Labs Targets API
  slug: fianu-labs-targets-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Manage organization team membership and invitations. Invite users, resend or revoke pending invitations, list members, and update or remove a member's roles. </p> </detail>
  name: Fianu Labs Team API
  slug: fianu-labs-team-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Manage asset-level team membership. List the principals (users and sub-teams) associated with a team and remove members. Membership grants propagate to downstream entities and assets. </p
  name: Fianu Labs Teams API
  slug: fianu-labs-teams-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The templates API from Fianu Labs, for templates.
  name: Fianu Labs Templates API
  slug: fianu-labs-templates-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The tenants API from Fianu Labs, for tenants.
  name: Fianu Labs Tenants API
  slug: fianu-labs-tenants-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Ticket-based approval workflows. List and inspect tickets, their conditions and activities, submit approval/denial activities, refresh stale approver snapshots, and stage gating tickets f
  name: Fianu Labs Tickets API
  slug: fianu-labs-tickets-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The Token API from Fianu Labs, for token.
  name: Fianu Labs Token API
  slug: fianu-labs-token-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The tokens API from Fianu Labs, for tokens.
  name: Fianu Labs Tokens API
  slug: fianu-labs-tokens-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> Fianu Tools API module. </p> </detail>
  name: Fianu Labs Tools API
  slug: fianu-labs-tools-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: <detail> <p> User-scoped administration endpoints, including a user's team memberships. </p> </detail>
  name: Fianu Labs Users API
  slug: fianu-labs-users-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The wif API from Fianu Labs, for wif.
  name: Fianu Labs Wif API
  slug: fianu-labs-wif-api
- baseURL: https://app.fianu.io/api
  baseurl_source: declared
  description: The wif-providers API from Fianu Labs, for wif-providers.
  name: Fianu Labs Wif Providers API
  slug: fianu-labs-wif-providers-api
artifact_total: 199
common:
- group: agent
  href: https://artifacts.apis.io/fianu-labs/llms/fianu-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fianu-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/fianu-labs/well-known/fianu-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fianu-labs-well-known.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fianu.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fianu.io/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fianu.io/
- group: auth
  title: ''
  type: Security
  url: https://www.fianu.io/security/vulnerability-management
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fianu.io/security/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fianu.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.fianu.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fianu.io/asset_inventory/properties/quick_start
- group: other
  href: https://artifacts.apis.io/fianu-labs/capabilities/fianu-labs-capability-edges.yml
  title: Fianu Labs Business Capability Map
  type: X-CapabilityMap
  url: capabilities/fianu-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fianu-labs/hosts/fianu-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fianu-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/fianu-labs/vendors/fianu-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fianu-labs-vendors.yml
- group: agent
  href: https://artifacts.apis.io/fianu-labs/agentic-access/fianu-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fianu-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fianu-labs/rules/fianu-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/fianu-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/fianu-labs/json-ld/fianu-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fianu-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/fianu-labs/vocabulary/fianu-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fianu-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fianu-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fianu-labs/data-model/fianu-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fianu-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/fianu-labs/errors/fianu-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fianu-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fianu-labs/conformance/fianu-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fianu-labs-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://fianu.io
- group: auth
  href: https://artifacts.apis.io/fianu-labs/security/fianu-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fianu-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fianu-labs/authentication/fianu-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fianu-labs-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fianu.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fianu.io/api
created: '2026-12-01'
description: Fianu Labs is a technology company focused on providing innovative solutions in the financial services sector. It offers a suite of APIs that enable developers to integrate advanced data analytics, risk assessment, and transaction processing capabilities into their applications. The platform emphasizes security, scalability, and ease of integration, targeting fintech startups, banks, and enterprise software providers seeking to enhance their product offerings with robust financial data services.
image: https://www.fianu.io/images/og/fianu-share.jpg
json_schemas:
- name: abstractAssetPropertiesIn
  property_count: 7
  slug: fianu-labs-abstract-asset-properties-in
- name: abstractAsset
  property_count: 14
  slug: fianu-labs-abstract-asset
- name: abstractAssetsIn
  property_count: 11
  slug: fianu-labs-abstract-assets-in
- name: abstractAssetsUp
  property_count: 7
  slug: fianu-labs-abstract-assets-up
- name: AnalysisResult is the response body for ticket analysis.
  property_count: 9
  slug: fianu-labs-analysis-result
- name: annotationV100
  property_count: 7
  slug: fianu-labs-annotation-v100
- name: AppendixDownloadURL represents a pre-signed download URL for a note appendix file.
  property_count: 6
  slug: fianu-labs-appendix-download-url
- name: AppendixVerificationResult represents the ledger verification result for an appendix file.
  property_count: 2
  slug: fianu-labs-appendix-verification-result
- name: applicationView100
  property_count: 17
  slug: fianu-labs-application-view100
- name: applicationWithAssetMetricsV200
  property_count: 19
  slug: fianu-labs-application-with-asset-metrics-v200
- name: approvalRequestTicketV010
  property_count: 0
  slug: fianu-labs-approval-request-ticket-v010
- name: AssetChangelogEntry represents a single changelog entry for an asset.
  property_count: 9
  slug: fianu-labs-asset-changelog-entry
- name: assetEdge
  property_count: 8
  slug: fianu-labs-asset-edge
- name: AssetSunburstMetric represents a single node in the asset sunburst metric.
  property_count: 4
  slug: fianu-labs-asset-sunburst-metric
- name: assetV200
  property_count: 23
  slug: fianu-labs-asset-v200
- name: assetsUnderDomain
  property_count: 0
  slug: fianu-labs-assets-under-domain
- name: 'BatchPodItem is one pod write inside a batch request. The scope

    (tenant/entity/asset) comes from the endpoint path; each item carries only

    the pod_type, its key (defaults to "config" when omitted — the notification

    convention), and the value to store.'
  property_count: 4
  slug: fianu-labs-batch-pod-item
- name: batchPodResponse
  property_count: 1
  slug: fianu-labs-batch-pod-response
- name: BatchSnapshotRequest is the POST body for batch asset snapshot.
  property_count: 5
  slug: fianu-labs-batch-snapshot-request
- name: BlockDef describes an HTML block available in the V6 block registry.
  property_count: 8
  slug: fianu-labs-block-def
- name: classV010
  property_count: 17
  slug: fianu-labs-class-v010
- name: classesV010
  property_count: 0
  slug: fianu-labs-classes-v010
- name: Collection is a StandardEntity wrapping CollectionDetail.
  property_count: 15
  slug: fianu-labs-collection-entity
- name: ConfirmActionResponse is the response body for confirming a pending agent action.
  property_count: 3
  slug: fianu-labs-confirm-action-response
- name: controlEntityRuleV100
  property_count: 3
  slug: fianu-labs-control-entity-rule-v100
- name: controlEntity
  property_count: 15
  slug: fianu-labs-control-entity
- name: ControlGroupAPIResponse
  property_count: 4
  slug: fianu-labs-control-group-apiresponse
- name: ControlHeatBarMetric
  property_count: 0
  slug: fianu-labs-control-heat-bar-metric
- name: ControlPolicyHistoryListResponse is the paginated response for control policy history.
  property_count: 2
  slug: fianu-labs-control-policy-history-list-response
- name: controlsUnderPolicyGroupV001
  property_count: 13
  slug: fianu-labs-controls-under-policy-group-v001
- name: createAnnotationV100
  property_count: 4
  slug: fianu-labs-create-annotation-v100
- name: CreateControlGroupRequest
  property_count: 0
  slug: fianu-labs-create-control-group-request
- name: createModuleV010
  property_count: 2
  slug: fianu-labs-create-module-v010
- name: DeployEntityFileResponse
  property_count: 5
  slug: fianu-labs-deploy-entity-file-response
- name: Response is the API response for a single deployment event.
  property_count: 10
  slug: fianu-labs-deployment-event-response
- name: domainV010
  property_count: 16
  slug: fianu-labs-domain-v010
- name: entityCatalogIOEntry
  property_count: 12
  slug: fianu-labs-entity-catalog-ioentry
- name: EntityCompareResult is the response for the entity comparison endpoint.
  property_count: 7
  slug: fianu-labs-entity-compare-result
- name: EntityPodItem extends PodItem with entity binding.
  property_count: 28
  slug: fianu-labs-entity-pod
- name: environmentV300
  property_count: 15
  slug: fianu-labs-environment-v300
- name: fianuEntityWorkflowV010
  property_count: 5
  slug: fianu-labs-fianu-entity-workflow-v010
- name: FindingsResponse is the API response envelope.
  property_count: 2
  slug: fianu-labs-findings-response
- name: formEntity
  property_count: 15
  slug: fianu-labs-form-entity
- name: FunctionDef describes a template function available in V6 block templates.
  property_count: 6
  slug: fianu-labs-function-def
- name: FunctionsCatalogResponse is the response for GET /reporting/catalog/v1/functions.
  property_count: 2
  slug: fianu-labs-functions-catalog-response
- name: gateAttestationSummaryV001
  property_count: 19
  slug: fianu-labs-gate-attestation-summary-v001
- name: gateAttestationV001
  property_count: 19
  slug: fianu-labs-gate-attestation-v001
- name: gateCheckRecord
  property_count: 4
  slug: fianu-labs-gate-check-record
- name: gateCheckRecords
  property_count: 0
  slug: fianu-labs-gate-check-records
- name: gateControlsV100
  property_count: 0
  slug: fianu-labs-gate-controls-v100
- name: groupV010
  property_count: 19
  slug: fianu-labs-group-v010
- name: groupsV010
  property_count: 0
  slug: fianu-labs-groups-v010
- name: ImportFrameworkRequest is the request body for framework import.
  property_count: 4
  slug: fianu-labs-import-framework-request
- name: IndexMemberDetail is the API-facing DTO for an index_members row.
  property_count: 10
  slug: fianu-labs-index-member-detail
- name: indexWithComputeState
  property_count: 16
  slug: fianu-labs-index-with-compute-state
- name: instanceDomainsV100
  property_count: 0
  slug: fianu-labs-instance-domains-v100
- name: instanceV100
  property_count: 17
  slug: fianu-labs-instance-v100
- name: instanceWithPlatformAndDomains
  property_count: 13
  slug: fianu-labs-instance-with-platform-and-domains
- name: instancesV100
  property_count: 0
  slug: fianu-labs-instances-v100
- name: integrationInstanceCredentialIn
  property_count: 6
  slug: fianu-labs-integration-instance-credential-in
- name: integrationInstanceCredential
  property_count: 9
  slug: fianu-labs-integration-instance-credential
- name: IntegrationRequestLogsResponse is returned by /entities/:entity_key/requests/logs.
  property_count: 5
  slug: fianu-labs-integration-request-logs-response
- name: labelIn
  property_count: 5
  slug: fianu-labs-label-in
- name: label
  property_count: 6
  slug: fianu-labs-label
- name: landscapeCapabilityRow
  property_count: 2
  slug: fianu-labs-landscape-capability-row
- name: landscapePlatformCard
  property_count: 4
  slug: fianu-labs-landscape-platform-card
- name: license
  property_count: 8
  slug: fianu-labs-license
- name: listControlsUnderPolicyGroupV001
  property_count: 0
  slug: fianu-labs-list-controls-under-policy-group-v001
- name: ListResponse is a list of deployment event responses.
  property_count: 0
  slug: fianu-labs-list-deployment-event-response
- name: listPlatformWithInstance
  property_count: 0
  slug: fianu-labs-list-platform-with-instance
- name: listReleaseFixedAssetJiraIssueView
  property_count: 0
  slug: fianu-labs-list-release-fixed-asset-jira-issue-view
- name: listReportCollectionV010
  property_count: 0
  slug: fianu-labs-list-report-collection-v010
- name: listReportEvidenceNoteSnapshotByAssetV001
  property_count: 0
  slug: fianu-labs-list-report-evidence-note-snapshot-by-asset-v001
- name: logWrapper
  property_count: 19
  slug: fianu-labs-log-wrapper
- name: MappingReport is the response body for framework import.
  property_count: 4
  slug: fianu-labs-mapping-report
- name: MetaCatalogResponse is the response for GET /reporting/catalog/v1/meta.
  property_count: 2
  slug: fianu-labs-meta-catalog-response
- name: monthlyAveragesResponse
  property_count: 9
  slug: fianu-labs-monthly-averages-response
- name: noteV170
  property_count: 8
  slug: fianu-labs-note-v170
- name: notificationCatalog
  property_count: 7
  slug: fianu-labs-notification-catalog
- name: notificationChannelHealth
  property_count: 6
  slug: fianu-labs-notification-channel-health
- name: 'EffectiveConfig is the merged config plus the ceiling the scope is allowed to

    author within.'
  property_count: 12
  slug: fianu-labs-notification-effective-config
- name: 'InboxListItemDTO is the bell API''s display representation of an inbox entry:'
  property_count: 7
  slug: fianu-labs-notification-inbox-item
- name: notificationIntegration
  property_count: 5
  slug: fianu-labs-notification-integration
- name: notificationMembershipNode
  property_count: 8
  slug: fianu-labs-notification-membership-node
- name: platformTypesV100
  property_count: 0
  slug: fianu-labs-platform-types-v100
- name: platformV100
  property_count: 18
  slug: fianu-labs-platform-v100
- name: pluginWithStatusV100
  property_count: 17
  slug: fianu-labs-plugin-with-status-v100
- name: pluginsV100
  property_count: 0
  slug: fianu-labs-plugins-v100
- name: Pod is the primary DTO for insert and upsert operations on a tenant pod.
  property_count: 21
  slug: fianu-labs-pod
- name: policyEntity
  property_count: 23
  slug: fianu-labs-policy-entity
- name: policy
  property_count: 11
  slug: fianu-labs-policy
- name: postLoginEventV100
  property_count: 13
  slug: fianu-labs-post-login-event-v100
- name: previewRequest
  property_count: 6
  slug: fianu-labs-preview-request
- name: 'PreviewResponse is the unified preview envelope: matched members for the

    requested page, plus pagination metadata with the true total count of

    matches (computed from the in-memory match set, no extra COUNT query).'
  property_count: 2
  slug: fianu-labs-preview-response
- name: 'PreviewTemplateRequest renders a block-based template with sample data for live preview.

    When sampleData is omitted the handler auto-generates it from the control''s

    plugin relations via schema discovery.'
  property_count: 4
  slug: fianu-labs-preview-template-request
- name: releaseDetails
  property_count: 10
  slug: fianu-labs-release-details
- name: ReplayRequest
  property_count: 5
  slug: fianu-labs-replay-request
- name: ReplayResponse
  property_count: 7
  slug: fianu-labs-replay-response
- name: reportCollectionV010
  property_count: 17
  slug: fianu-labs-report-collection-v010
- name: reportEvidenceNoteSnapshot
  property_count: 10
  slug: fianu-labs-report-evidence-note-snapshot
- name: reportInvoiceRequest
  property_count: 2
  slug: fianu-labs-report-invoice-request
- name: reportInvoiceResponse
  property_count: 2
  slug: fianu-labs-report-invoice-response
- name: reportModuleV010
  property_count: 4
  slug: fianu-labs-report-module-v010
- name: reportTargetEnvironmentV010
  property_count: 16
  slug: fianu-labs-report-target-environment-v010
- name: runTransformInV010
  property_count: 2
  slug: fianu-labs-run-transform-in-v010
- name: successResponseV010
  property_count: 3
  slug: fianu-labs-success-response-v010
- name: SummaryResponse is the response body for evidence summarization endpoints.
  property_count: 2
  slug: fianu-labs-summary-response
- name: TestEntityFileResponse
  property_count: 5
  slug: fianu-labs-test-entity-file-response
- name: ToolLandscapeResponse
  property_count: 0
  slug: fianu-labs-tool-landscape-response
- name: TopOrBottomPerformingAssetsForControlMetric
  property_count: 2
  slug: fianu-labs-top-or-bottom-performing-assets-for-control-metric
- name: TopOrBottomPerformingAssetsMetric
  property_count: 0
  slug: fianu-labs-top-or-bottom-performing-assets-metric
- name: UpcomingRelease is the API DTO for an upcoming release row.
  property_count: 9
  slug: fianu-labs-upcoming-release
- name: UpdateControlGroupRequest
  property_count: 0
  slug: fianu-labs-update-control-group-request
- name: updateModuleV010
  property_count: 3
  slug: fianu-labs-update-module-v010
- name: usage
  property_count: 23
  slug: fianu-labs-usage
- name: userV010
  property_count: 10
  slug: fianu-labs-user-v010
- name: usersV010
  property_count: 0
  slug: fianu-labs-users-v010
- name: ytdSummaryResponse
  property_count: 6
  slug: fianu-labs-ytd-summary-response
jsonld:
- class_count: 120
  name: Fianu Labs Context
  property_count: 309
  slug: fianu-labs-context
layout: provider
modified: '2026-12-01'
name: Fianu Labs
nav: Providers
network: true
overview: 'Fianu Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 72 APIs, including Abstract Assets API, Access Tokens API, Accounts API, and 69 more. Tagged areas include Software Governance, Fintech, API Platform, Security, and Compliance.


  The Fianu Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fianu Labs'' developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, API reference, and 20 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Fianu Labs API Rules
  rule_count: 65
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 20
  slug: fianu-labs-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 45.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.7
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 72
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Fianu Labs Authentication
  slug: fianu-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fianu Labs Domain Security
  slug: fianu-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: fianu-labs-billing-fetch-invoice
  slug: fianu-labs-billing-fetch-invoice
  url: https://artifacts.apis.io/fianu-labs/skills/fianu-labs-billing-fetch-invoice.md
- name: fianu-labs-entity-retrieval
  slug: fianu-labs-entity-retrieval
  url: https://artifacts.apis.io/fianu-labs/skills/fianu-labs-entity-retrieval.md
- name: fianu-labs-notification-read
  slug: fianu-labs-notification-read
  url: https://artifacts.apis.io/fianu-labs/skills/fianu-labs-notification-read.md
- name: fianu-labs-register-and-fetch-users
  slug: fianu-labs-register-and-fetch-users
  url: https://artifacts.apis.io/fianu-labs/skills/fianu-labs-register-and-fetch-users.md
slug: fianu-labs
tags:
- Software Governance
- Fintech
- API Platform
- Security
- Compliance
website: https://fianu.io
---
