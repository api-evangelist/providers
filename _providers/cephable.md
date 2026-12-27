---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 143
  human_in_the_loop: 11
  name: Cephable Agentic Access
  operation_count: 271
  slug: cephable-agentic-access
  summary_line: 271 operations · 143 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Agent API from Cephable — 11 operation(s) for agent.
  name: Cephable Agent API
  slug: cephable-agent-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Authentication API from Cephable — 8 operation(s) for authentication.
  name: Cephable Authentication API
  slug: cephable-authentication-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The ClientApplication API from Cephable — 4 operation(s) for clientapplication.
  name: Cephable Client Application API
  slug: cephable-clientapplication-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The ClientOnboarding API from Cephable — 1 operation(s) for clientonboarding.
  name: Cephable Client Onboarding API
  slug: cephable-clientonboarding-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Config API from Cephable — 1 operation(s) for config.
  name: Cephable Config API
  slug: cephable-config-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Device API from Cephable — 22 operation(s) for device.
  name: Cephable Device API
  slug: cephable-device-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The DeviceCommand API from Cephable — 9 operation(s) for devicecommand.
  name: Cephable Device Command API
  slug: cephable-devicecommand-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The DeviceProfile API from Cephable — 15 operation(s) for deviceprofile.
  name: Cephable Device Profile API
  slug: cephable-deviceprofile-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The License API from Cephable — 5 operation(s) for license.
  name: Cephable License API
  slug: cephable-license-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The McpServer API from Cephable — 19 operation(s) for mcpserver.
  name: Cephable MCP Server API
  slug: cephable-mcpserver-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The ModelReference API from Cephable — 12 operation(s) for modelreference.
  name: Cephable Model Reference API
  slug: cephable-modelreference-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Organization API from Cephable — 46 operation(s) for organization.
  name: Cephable Organization API
  slug: cephable-organization-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The OrganizationScim API from Cephable — 2 operation(s) for organizationscim.
  name: Cephable Organization SCIM API
  slug: cephable-organizationscim-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Scim API from Cephable — 5 operation(s) for scim.
  name: Cephable SCIM API
  slug: cephable-scim-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Scope API from Cephable — 1 operation(s) for scope.
  name: Cephable Scope API
  slug: cephable-scope-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Skill API from Cephable — 21 operation(s) for skill.
  name: Cephable Skill API
  slug: cephable-skill-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The SystemNotifications API from Cephable — 8 operation(s) for systemnotifications.
  name: Cephable System Notifications API
  slug: cephable-systemnotifications-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The User API from Cephable — 18 operation(s) for user.
  name: Cephable User API
  slug: cephable-user-api
- baseURL: https://services.cephable.com/
  baseurl_source: declared
  description: The Health Check API from Cephable — 1 operation(s) for health check.
  name: Cephable Health Check API
  slug: cephable-health-check-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/cephable/capabilities/cephable-capability-edges.yml
  title: Cephable Business Capability Map
  type: CapabilityMap
  url: capabilities/cephable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cephable/agentic-access/cephable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cephable-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cephable/plans/cephable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cephable-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cephable/rules/cephable-rules.yml
  title: ''
  type: Spectral
  url: rules/cephable-rules.yml
- group: design
  href: https://artifacts.apis.io/cephable/json-ld/cephable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cephable-context.jsonld
- group: design
  href: https://artifacts.apis.io/cephable/vocabulary/cephable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cephable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cephable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cephable/data-model/cephable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cephable-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cephable/changelog/cephable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cephable-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cephable/authentication/cephable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cephable-authentication.yml
- group: design
  href: https://artifacts.apis.io/cephable/errors/cephable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cephable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cephable/conformance/cephable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cephable-conformance.yml
- group: other
  href: https://artifacts.apis.io/cephable/hosts/cephable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cephable-hosts.yml
- group: other
  href: https://artifacts.apis.io/cephable/vendors/cephable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cephable-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cephable/security/cephable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cephable-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://cephable.com/documentation/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cephable.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://cephable.com/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://cephable.com/support/
- group: company
  title: ''
  type: Blog
  url: https://cephable.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cephable.com/pricing/
created: '2026-11-29'
description: Cephable is an on‑device AI productivity assistant that runs locally on your hardware, enabling you to control, create, and automate work without any cloud dependency. It offers secure, private AI capabilities directly on the device, targeting professionals who need offline, data‑protected automation and workflow assistance across various applications.
json_schemas:
- name: AgentSkillModel
  property_count: 36
  slug: cephable-agent-skill-model
- name: DeviceTypeModel
  property_count: 35
  slug: cephable-device-type-model
- name: GenAIModelReferenceModel
  property_count: 35
  slug: cephable-gen-aimodel-reference-model
- name: McpServerRegistrationModel
  property_count: 38
  slug: cephable-mcp-server-registration-model
- name: OrganizationModel
  property_count: 32
  slug: cephable-organization-model
- name: UserDeviceModel
  property_count: 49
  slug: cephable-user-device-model
jsonld:
- class_count: 120
  name: Cephable Context
  property_count: 465
  slug: cephable-context
layout: provider
modified: '2026-11-29'
name: Cephable
nav: Providers
network: true
overview: 'Cephable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Agent API, Authentication API, Client Application API, and 16 more. Tagged areas include Company, Artificial Intelligence, Productivity, On-Device, and Automation.


  The Cephable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cephable''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Cephable Plans Pricing
  plan_count: 3
  slug: cephable-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Cephable API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 6
  slug: cephable-rules
scopes:
- name: Cephable Scopes
  scope_count: 0
  slug: cephable-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.66
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 57.6
    developer_ergonomics: 55.1
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cephable Authentication
  slug: cephable-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cephable Domain Security
  slug: cephable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cephable
tags:
- Company
- Artificial Intelligence
- Productivity
- On-Device
- Automation
website: https://cephable.com/developers/
---
