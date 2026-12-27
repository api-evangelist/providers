---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Hewlett Packard Enterprise Agentic Access
  operation_count: 20
  slug: hpe-agentic-access
  summary_line: 20 operations · 14 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Unified REST API gateway for HPE GreenLake edge-to-cloud services including Compute Ops Management, Data Services Cloud Console, identity, workspaces, and API client credentials. Conforms to OpenAPI 3
  name: HPE GreenLake API
  slug: greenlake-api
- baseURL: https://global.api.greenlake.hpe.com
  baseurl_source: declared
  description: The Authorization API from Hewlett Packard Enterprise — 7 operation(s) for authorization.
  name: Hewlett Packard Enterprise Authorization API
  phrasing_intents:
  - id: createScopeGroup
    intent: Create a scope group
    question: How do I group a set of scopes together for role assignment?
  - id: getScopeGroup
    intent: Get a scope group
    question: What scopes are in a given scope group?
  - id: updateScopeGroup
    intent: Update a scope group
    question: Can I change the scopes in an existing scope group?
  - id: deleteScopeGroup
    intent: Delete a scope group
    question: How do I remove a scope group?
  - id: listScopes
    intent: List scopes in a scope group
    question: Which scopes are included in a scope group?
  - id: addScopesBatch
    intent: Add scopes to a scope group
    question: How do I add several resources to a scope group at once?
  - id: removeScopesBulk
    intent: Remove many scopes from a scope group
    question: How do I remove multiple scopes from a scope group?
  - id: createRoleAssignment
    intent: Assign a role to a user or group
    question: How do I give a user a role on a scope group?
  phrasing_ops: 11
  slug: hpe-authorization-api
- baseURL: https://global.api.greenlake.hpe.com
  baseurl_source: declared
  description: The Identity API from Hewlett Packard Enterprise — 2 operation(s) for identity.
  name: Hewlett Packard Enterprise Identity API
  phrasing_intents:
  - id: listUsers
    intent: List users in the workspace
    question: Who are the users in my GreenLake workspace?
  - id: inviteUser
    intent: Invite a user to the workspace
    question: How do I invite a new person to my workspace?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user's preferences
    question: How do I change a user's preferences?
  - id: deleteUser
    intent: Delete a user from the workspace
    question: How do I remove a user from the workspace?
  phrasing_ops: 5
  slug: hpe-identity-api
- baseURL: https://global.api.greenlake.hpe.com
  baseurl_source: declared
  description: The Workspaces API from Hewlett Packard Enterprise — 3 operation(s) for workspaces.
  name: Hewlett Packard Enterprise Workspaces API
  phrasing_intents:
  - id: listCredentials
    intent: List API client credentials
    question: Which API client credentials exist in my workspace?
  - id: createCredential
    intent: Create an API client credential
    question: How do I issue a new client secret for an API client?
  - id: deleteCredential
    intent: Delete an API client credential
    question: How do I revoke an old API client credential?
  - id: resetCredential
    intent: Regenerate an API client credential's secret
    question: How do I rotate the secret of an existing API client credential?
  phrasing_ops: 4
  slug: hpe-workspaces-api
artifact_total: 16
collections:
- collection_type: open
  name: HPE GreenLake Authorization API
  slug: open-hpe-authorization-api
- collection_type: open
  name: HPE GreenLake Authorization Identity API
  slug: open-hpe-identity-api
- collection_type: open
  name: HPE GreenLake Authorization Workspaces API
  slug: open-hpe-workspaces-api
- collection_type: open
  name: HPE GreenLake API
  slug: open-hpe
common:
- group: operate
  href: https://artifacts.apis.io/hpe/rate-limits/hpe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hpe-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hpe/rules/hpe-rules.yml
  title: ''
  type: Spectral
  url: rules/hpe-rules.yml
- group: design
  href: https://artifacts.apis.io/hpe/vocabulary/hpe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hpe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hpe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/hpe/changelog/hpe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hpe-changelog.yml
- group: design
  href: https://artifacts.apis.io/hpe/conventions/hpe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hpe-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hpe/lifecycle/hpe-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hpe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hpe/lifecycle/hpe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hpe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hpe/conformance/hpe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hpe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hpe/llms/hpe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hpe-llms.txt
- group: other
  href: https://artifacts.apis.io/hpe/hosts/hpe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hpe-hosts.yml
- group: other
  href: https://artifacts.apis.io/hpe/vendors/hpe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hpe-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.greenlake.hpe.com/docs/greenlake/services/compute-ops-mgmt/ahs/guide
- group: other
  href: https://artifacts.apis.io/hpe/capabilities/hpe-capability-edges.yml
  title: Hewlett Packard Enterprise Business Capability Map
  type: CapabilityMap
  url: capabilities/hpe-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hpe/agentic-access/hpe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hpe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hpe/security/hpe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hpe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hpe/authentication/hpe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hpe-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HewlettPackard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hewlett-packard-enterprise
- group: company
  title: ''
  type: Website
  url: https://www.hpe.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.greenlake.hpe.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hpe.com
- group: start
  title: ''
  type: Signup
  url: https://common.cloud.hpe.com/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HPE
coverage:
  checked: '2026-10-04'
  detail: Documentation pages are rendered via Redocly and the API host returns 403 for OpenAPI endpoints, preventing machine-readable spec retrieval.
  evidence:
  - status: 403
    url: https://global.api.greenlake.hpe.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-11'
description: Hewlett Packard Enterprise (HPE) is a global edge-to-cloud technology company providing servers, storage, networking, and hybrid cloud services, with HPE GreenLake serving as the unified edge-to-cloud platform delivering infrastructure as a service. The HPE GreenLake developer platform exposes OpenAPI 3.0 REST APIs covering compute, storage, networking, data services, identity, and workspace management, all authenticated via OAuth 2.0 client credentials and bearer tokens through a unified global API gateway.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hpe.png
layout: provider
modified: '2026-05-11'
name: Hewlett Packard Enterprise
nav: Providers
network: true
overview: 'Hewlett Packard Enterprise publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authorization API, Identity API, Workspaces API, and 1 more. Tagged areas include Cloud, Edge to Cloud, Infrastructure-as-a-Service, Compute, and Storage.


  The Hewlett Packard Enterprise catalog on APIs.io includes 1 Spectral governance ruleset.


  Hewlett Packard Enterprise''s developer surface includes changelog, getting-started guide, authentication, documentation, signup flow, and 19 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 10
  name: Hewlett Packard Enterprise Rate Limits
  slug: hpe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Hewlett Packard Enterprise API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: hpe-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.8
    catalog_earned_first_party: 12.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 28.0
    contract_quality: 55.0
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/hpe/hpe-2026-06-20T182854.png
security:
- kind: authentication
  name: Hewlett Packard Enterprise Authentication
  slug: hpe-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hewlett Packard Enterprise Domain Security
  slug: hpe-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: hpe-create-scope-group-with-scopes
  slug: hpe-create-scope-group-with-scopes
  url: https://artifacts.apis.io/hpe/skills/hpe-create-scope-group-with-scopes.md
- name: hpe-invite-and-verify-user
  slug: hpe-invite-and-verify-user
  url: https://artifacts.apis.io/hpe/skills/hpe-invite-and-verify-user.md
- name: hpe-workspaces-manage-credentials
  slug: hpe-workspaces-manage-credentials
  url: https://artifacts.apis.io/hpe/skills/hpe-workspaces-manage-credentials.md
slug: hpe
tags:
- Cloud
- Edge to Cloud
- Infrastructure-as-a-Service
- Compute
- Storage
- Networking
- Hybrid Cloud
- Enterprise IT
- Data Center
website: https://www.hpe.com
---
