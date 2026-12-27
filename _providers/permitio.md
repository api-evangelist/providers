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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 150
  human_in_the_loop: 3
  name: Permit.io Agentic Access
  operation_count: 263
  slug: permitio-agentic-access
  summary_line: 263 operations · 150 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: None
  name: Permit.io Access Requests (EAP) API
  slug: permitio-access-requests-eap-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Activity Log API from Permit.io, for activity log.
  name: Permit.io Activity Log API
  slug: permitio-activity-log-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The API History API from Permit.io, for api history.
  name: Permit.io API History API
  slug: permitio-api-history-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The API Keys API from Permit.io, for api keys.
  name: Permit.io API Keys API
  slug: permitio-api-keys-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Audit Elements Data API from Permit.io, for audit elements data.
  name: Permit.io Audit Elements Data API
  slug: permitio-audit-elements-data-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Audit Log Replay API from Permit.io, for audit log replay.
  name: Permit.io Audit Log Replay API
  slug: permitio-audit-log-replay-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Audit Logs API from Permit.io, for audit logs.
  name: Permit.io Audit Logs API
  slug: permitio-audit-logs-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: None
  name: Permit.io Bulk Operations API
  slug: permitio-bulk-operations-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Represents a "mini" ABAC rule comprised of (UserSet, Action, ResourceSet). If such tuple exists, it means all users matching the UserSet can perform the Action on the resources matching ResourceSet. E
  name: Permit.io Condition Set Rules API
  slug: permitio-condition-set-rules-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Condition sets are sets of objects that are dynamically defined based on conditions on the objects' attributes. Conditions sets allows you the flexibility of ABAC with the simplicity of RBAC. There ar
  name: Permit.io Condition Sets API
  slug: permitio-condition-sets-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: 'Customer self-service organization data export (PER-14389). Async job: `POST /v2/data-export` starts a background export of the caller''s own organization; `GET /v2/data-export/{task_id}` polls it and,'
  name: Permit.io Data Export API
  slug: permitio-data-export-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Deprecated API from Permit.io, for deprecated.
  name: Permit.io Deprecated API
  slug: permitio-deprecated-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Elements Configs (EAP) API from Permit.io, for elements configs (eap).
  name: Permit.io Elements Configs (EAP) API
  slug: permitio-elements-configs-eap-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: None
  name: Permit.io Email Configurations API
  slug: permitio-email-configurations-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: None
  name: Permit.io Email Templates API
  slug: permitio-email-templates-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Environments are silos contained within projects that enables you to safely iterate on changes. Environments allow you to manage your policy throughout your entire development lifecycle, from dev to p
  name: Permit.io Environments API
  slug: permitio-environments-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Groups API from Permit.io, for groups.
  name: Permit.io Groups API
  slug: permitio-groups-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Implicit Grants API from Permit.io, for implicit grants.
  name: Permit.io Implicit Grants API
  slug: permitio-implicit-grants-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Invites API from Permit.io, for invites.
  name: Permit.io Invites API
  slug: permitio-invites-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Members API from Permit.io, for members.
  name: Permit.io Members API
  slug: permitio-members-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The OPAL Data ( EAP ) API from Permit.io, for opal data ( eap ).
  name: Permit.io OPAL Data ( EAP ) API
  slug: permitio-opal-data-eap-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Operation Approval (EAP) API from Permit.io, for operation approval (eap).
  name: Permit.io Operation Approval (EAP) API
  slug: permitio-operation-approval-eap-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: 'The Organizations API gives you access to control and manage your Permit organizations. An organization represents a **single billable account** (i.e: a company using Permit). You may invite your team'
  name: Permit.io Organizations API
  slug: permitio-organizations-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Policy Decision Points API from Permit.io, for policy decision points.
  name: Permit.io Policy Decision Points API
  slug: permitio-policy-decision-points-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Policy Git Repositories API from Permit.io, for policy git repositories.
  name: Permit.io Policy Git Repositories API
  slug: permitio-policy-git-repositories-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Policy Guards (EAP) API from Permit.io, for policy guards (eap).
  name: Permit.io Policy Guards (EAP) API
  slug: permitio-policy-guards-eap-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Projects let you manage permissions for different business objectives from a single Permit account. For example, you can create one project called "Billing App" and another project called "Web App". E
  name: Permit.io Projects API
  slug: permitio-projects-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Proxy Config is set to enable the Permit Proxy to make proxied requests as part of the Frontend AuthZ.
  name: Permit.io Proxy Config API
  slug: permitio-proxy-config-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Relationship tuples API from Permit.io, for relationship tuples.
  name: Permit.io Relationship tuples API
  slug: permitio-relationship-tuples-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Resource Action Groups are groups of actions that are assigned to a role as one action.
  name: Permit.io Resource Action Groups API
  slug: permitio-resource-action-groups-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Actions are the various ways you can interact with a resource or affect the resource. Each (resource, action) pair defines a unique permission level.
  name: Permit.io Resource Actions API
  slug: permitio-resource-actions-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Resource attributes allow you to specify an arbitrary schema attributes that are part of the definition of resource and must be included in any of its instances. Attributes are used to enforce attribu
  name: Permit.io Resource Attributes API
  slug: permitio-resource-attributes-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Resource instances are instances of resource types. An instance represents **a single object** in your system on which you'd want to enforce authorization. You can use this API to store tenancy data (
  name: Permit.io Resource Instances API
  slug: permitio-resource-instances-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Resource Relations API from Permit.io, for resource relations.
  name: Permit.io Resource Relations API
  slug: permitio-resource-relations-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Roles allow you to associate permissions indirectly via a job function. Resource roles allow you to grant roles that are scoped to a resource, thus expressing ownership or arbitrary relationships betw
  name: Permit.io Resource Roles API
  slug: permitio-resource-roles-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: Resources are *types* of objects or feature names that you wish to protect (or gate) with permissions. For example, if you build a document-sharing app like google docs, you might want to define a "do
  name: Permit.io Resources API
  slug: permitio-resources-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: 'Role Assignments are RBAC-constructs that state that a actor (i.e: user) is assigned a role within a tenant. With role assignments you can assign or unassign roles to a user. Role assignment define th'
  name: Permit.io Role Assignments API
  slug: permitio-role-assignments-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: 'Roles allow you to associate permissions indirectly via a job function. The Roles API allows you to manipulate roles: assign or unassign permissions to a role, define hierarchy between roles or define'
  name: Permit.io Roles API
  slug: permitio-roles-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Scope Configurations API from Permit.io, for scope configurations.
  name: Permit.io Scope Configurations API
  slug: permitio-scope-configurations-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: A tenant is a group of users that share a common organizational identity. Each tenant is a silo that can enforce strict boundaries between your customers. You can associate your protected objects with
  name: Permit.io Tenants API
  slug: permitio-tenants-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: 'User attributes allow you to specify an arbitrary schema attributes that are part of the definition of the User resource. Attributes are used to enforce attribute-based access control policies. *NOTE:'
  name: Permit.io User Attributes API
  slug: permitio-user-attributes-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The User Invites API from Permit.io, for user invites.
  name: Permit.io User Invites API
  slug: permitio-user-invites-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: 'Users represent human end-users of your applications that you''d like to enforce permissions on. You must create a user object in Permit.io prior to trying to enforce permissions for that user. A user '
  name: Permit.io Users API
  slug: permitio-users-api
- baseURL: https://api.permit.io
  baseurl_source: declared
  description: The Users Elements Data API from Permit.io, for users elements data.
  name: Permit.io Users Elements Data API
  slug: permitio-users-elements-data-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/permitio/capabilities/permitio-capability-edges.yml
  title: Permit.io Business Capability Map
  type: CapabilityMap
  url: capabilities/permitio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/permitio/agentic-access/permitio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/permitio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/permitio/rules/permitio-rules.yml
  title: ''
  type: Spectral
  url: rules/permitio-rules.yml
- group: design
  href: https://artifacts.apis.io/permitio/json-ld/permitio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/permitio-context.jsonld
- group: design
  href: https://artifacts.apis.io/permitio/vocabulary/permitio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/permitio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/permitio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/permitio/data-model/permitio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/permitio-data-model.yml
- group: design
  href: https://artifacts.apis.io/permitio/errors/permitio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/permitio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/permitio/conformance/permitio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/permitio-conformance.yml
- group: other
  href: https://artifacts.apis.io/permitio/hosts/permitio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/permitio-hosts.yml
- group: auth
  href: https://artifacts.apis.io/permitio/security/permitio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permitio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/permitio/authentication/permitio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/permitio-authentication.yml
created: '2026-11-30'
description: Permit.io provides fine‑grained authorization as a service for applications, APIs, and AI agents. It offers a policy engine, runtime PDP, and tools such as MCP Gateway, Coding Agents, and Elements to manage permissions, approvals, and audit logs. The platform supports RBAC, ABAC, ReBAC and PBAC, integrates with existing IdPs, and is built on open‑source components like OPA and OPAL. Permit.io serves enterprises across finance, healthcare, government, and cybersecurity, delivering low‑latency decisions and compliance features such as SOC 2, HIPAA, GDPR, and CCPA.
json_schemas:
- name: FullData
  property_count: 13
  slug: permitio-data-generator-lib-schemas-schema-opal-data-full-data
- name: OrgMemberReadWithGrants
  property_count: 18
  slug: permitio-org-member-read-with-grants
- name: FullData
  property_count: 13
  slug: permitio-permit-backend-schemas-schema-opal-data-full-data
- name: RelationshipTupleRead
  property_count: 18
  slug: permitio-relationship-tuple-read
- name: ResourceRead
  property_count: 19
  slug: permitio-resource-read
- name: ResourceRoleRead
  property_count: 15
  slug: permitio-resource-role-read
jsonld:
- class_count: 120
  name: Permitio Context
  property_count: 204
  slug: permitio-context
layout: provider
modified: '2026-11-30'
name: Permit.io
nav: Providers
network: true
overview: 'Permit.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Access Requests (EAP) API, Activity Log API, API History API, and 41 more. Tagged areas include Authorization, Access Control, Policy Engine, API Security, and AI Agents.


  The Permit.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Permit.io''s developer surface includes authentication and 11 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Permit.io API Rules
  rule_count: 57
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 18
  slug: permitio-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 13.4
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Permit.io Authentication
  slug: permitio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Permit.io Domain Security
  slug: permitio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: permitio-manage-resource-action-groups
  slug: permitio-manage-resource-action-groups
  url: https://artifacts.apis.io/permitio/skills/permitio-manage-resource-action-groups.md
- name: permitio-manage-resource-relations
  slug: permitio-manage-resource-relations
  url: https://artifacts.apis.io/permitio/skills/permitio-manage-resource-relations.md
- name: permitio-manage-resources
  slug: permitio-manage-resources
  url: https://artifacts.apis.io/permitio/skills/permitio-manage-resources.md
- name: permitio-resource-instances-crud
  slug: permitio-resource-instances-crud
  url: https://artifacts.apis.io/permitio/skills/permitio-resource-instances-crud.md
slug: permitio
tags:
- Authorization
- Access Control
- Policy Engine
- API Security
- AI Agents
- Enterprise
- Compliance
---
