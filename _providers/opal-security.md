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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to access rules
  name: Opal Security Access Rules API
  phrasing_intents:
  - id: get_access_rules
    intent: List access rules
    question: Which access rules are configured for my organization?
  - id: create_access_rule
    intent: Create an access rule
    question: How do I create a new access rule for a group?
  - id: get_access_rule
    intent: Get an access rule
    question: What clauses and status does a specific access rule have?
  - id: update_access_rule
    intent: Update an access rule
    question: How do I change the clauses of an existing access rule?
  phrasing_ops: 4
  slug: opal-security-access-rules-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to apps
  name: Opal Security Apps API
  phrasing_intents:
  - id: getApps
    intent: List apps
    question: Which apps are configured in Opal?
  - id: getApp
    intent: Get an app
    question: What are the settings of one app?
  - id: getSyncErrors
    intent: List sync errors
    question: What sync errors have happened since the last successful sync?
  phrasing_ops: 3
  slug: opal-security-apps-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to bundles
  name: Opal Security Bundles API
  phrasing_intents:
  - id: getBundles
    intent: List bundles
    question: Which bundles are defined in Opal?
  - id: createBundle
    intent: Create a bundle
    question: How do I create a new bundle?
  - id: getBundle
    intent: Get a bundle
    question: What are the details of one bundle?
  - id: deleteBundle
    intent: Delete a bundle
    question: How do I delete a bundle?
  - id: updateBundle
    intent: Update a bundle
    question: How do I rename a bundle?
  - id: getBundleResources
    intent: List a bundle's resources
    question: Which resources belong to a bundle?
  - id: addBundleResource
    intent: Add a resource to a bundle
    question: How do I add a resource to a bundle?
  - id: removeBundleResource
    intent: Remove a resource from a bundle
    question: How do I remove a resource from a bundle?
  phrasing_ops: 13
  slug: opal-security-bundles-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to configuration templates
  name: Opal Security Configuration Templates API
  phrasing_intents:
  - id: getConfigurationTemplates
    intent: List configuration templates
    question: Which configuration templates are defined in Opal?
  - id: createConfigurationTemplate
    intent: Create a configuration template
    question: How do I create a new configuration template with MFA required?
  - id: updateConfigurationTemplate
    intent: Update a configuration template
    question: How do I change the visibility of an existing configuration template?
  - id: deleteConfigurationTemplate
    intent: Delete a configuration template
    question: How do I delete a configuration template?
  phrasing_ops: 4
  slug: opal-security-configuration-templates-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to request reviewer delegations
  name: Opal Security Delegations API
  phrasing_intents:
  - id: getDelegations
    intent: List access review delegations
    question: Who is reviewing access review requests for a user?
  - id: createDelegation
    intent: Delegate access review requests
    question: How do I let someone else review my access review requests?
  - id: getDelegation
    intent: Get one access review delegation
    question: What are the start and end times of a specific delegation?
  - id: deleteDelegation
    intent: Delete an access review delegation
    question: How do I stop a delegation from reviewing my requests?
  phrasing_ops: 4
  slug: opal-security-delegations-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to event streaming connections
  name: Opal Security Event Streams API
  phrasing_intents:
  - id: getEventStreams
    intent: List event streaming connections
    question: Which event streams are configured for my organization?
  - id: createEventStream
    intent: Create an event streaming connection
    question: How do I send audit events to a webhook URL?
  - id: updateEventStream
    intent: Update an event streaming connection
    question: Can I turn an event stream on or off?
  - id: deleteEventStream
    intent: Delete an event streaming connection
    question: How do I stop sending events to a webhook by deleting the stream?
  phrasing_ops: 4
  slug: opal-security-event-streams-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to events
  name: Opal Security Events API
  phrasing_intents:
  - id: events
    intent: List security events
    question: What security events happened in Opal yesterday?
  - id: getEvent
    intent: Get a security event
    question: What happened in a specific security event?
  phrasing_ops: 2
  slug: opal-security-events-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to group bindings
  name: Opal Security Group Bindings API
  phrasing_intents:
  - id: getGroupBindings
    intent: List group bindings
    question: Which groups are bound to which other groups in Opal?
  - id: createGroupBinding
    intent: Create a group binding
    question: How do I bind a source group to a list of target groups?
  - id: updateGroupBindings
    intent: Bulk update group bindings
    question: How do I change several group bindings at once?
  - id: getGroupBinding
    intent: Get a group binding
    question: What does one group binding contain?
  - id: deleteGroupBinding
    intent: Delete a group binding
    question: How do I unbind groups that are no longer needed?
  phrasing_ops: 5
  slug: opal-security-group-bindings-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to groups
  name: Opal Security Groups API
  phrasing_intents:
  - id: getGroups
    intent: List security groups
    question: Which security groups exist in my organization?
  - id: updateGroups
    intent: Bulk update security groups
    question: How do I update many security groups at once?
  - id: createGroup
    intent: Create a security group
    question: How do I create a new security group?
  - id: getGroup
    intent: Get a security group
    question: What are the details of one security group?
  - id: delete_group
    intent: Delete a security group
    question: How do I delete a security group?
  - id: get_group_message_channels
    intent: List a group's message channels
    question: Which message channels are attached to a group?
  - id: set_group_message_channels
    intent: Set a group's message channels
    question: How do I change where a group's audit messages go?
  - id: get_group_on_call_schedules
    intent: List a group's on-call schedules
    question: Which on-call schedules does a group have?
  phrasing_ops: 28
  slug: opal-security-groups-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to IDP group mappings
  name: Opal Security Idp Group Mappings API
  phrasing_intents:
  - id: getIdpGroupMappings
    intent: Get all group mappings for an app
    question: Which Okta groups are mapped to an application?
  - id: updateIdpGroupMappings
    intent: Replace all group mappings for an app
    question: How do I overwrite every group mapping on an app at once?
  - id: getIdpGroupMapping
    intent: Get one group mapping for an app
    question: What role mapping exists for a single group on an app?
  - id: createIdpGroupMapping
    intent: Create or update a group mapping
    question: How do I map an Okta group to an application?
  - id: delete_idp_group_mappings
    intent: Delete a group mapping
    question: How do I unmap a group from an application?
  phrasing_ops: 5
  slug: opal-security-idp-group-mappings-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to message channels
  name: Opal Security Message Channels API
  phrasing_intents:
  - id: get_message_channels
    intent: List message channels
    question: Which message channels are configured for notifications?
  - id: create_message_channel
    intent: Create a message channel
    question: How do I add a new message channel for notifications?
  - id: get_message_channel
    intent: Get a message channel
    question: How do I look up one message channel by ID?
  phrasing_ops: 3
  slug: opal-security-message-channels-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to non-human identities
  name: Opal Security Non Human Identities API
  phrasing_intents:
  - id: get_nhis
    intent: List non-human identities
    question: Which service accounts and machine identities exist in my organization?
  phrasing_ops: 1
  slug: opal-security-non-human-identities-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to on-call schedules
  name: Opal Security On Call Schedules API
  phrasing_intents:
  - id: get_on_call_schedules
    intent: List on-call schedules
    question: Which on-call schedules are configured in Opal?
  - id: create_on_call_schedule
    intent: Create an on-call schedule
    question: How do I create an on-call schedule from a third-party provider?
  - id: get_on_call_schedule
    intent: Get an on-call schedule
    question: How do I look up one on-call schedule by ID?
  phrasing_ops: 3
  slug: opal-security-on-call-schedules-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to OpalQuery
  name: Opal Security Opal Queries API
  phrasing_intents:
  - id: runOpalQuery
    intent: Run an ad-hoc OpalQuery
    question: Can I run a one-off query against users, resources or groups?
  phrasing_ops: 1
  slug: opal-security-opal-queries-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to owners
  name: Opal Security Owners API
  phrasing_intents:
  - id: get_owners
    intent: List owners
    question: Which owners exist in Opal?
  - id: createOwner
    intent: Create an owner
    question: How do I create an owner with a list of users?
  - id: updateOwners
    intent: Bulk update owners
    question: Can I update several owners in one request?
  - id: getOwner
    intent: Get an owner
    question: What are the details of a specific owner?
  - id: delete_owner
    intent: Delete an owner
    question: How do I delete an owner?
  - id: getOwnerFromName
    intent: Look up an owner by name
    question: How do I get an owner object when I only know their name?
  - id: get_owner_users
    intent: List users on an owner
    question: Who are the users assigned to an owner?
  - id: set_owner_users
    intent: Replace an owner's user list
    question: How do I replace the users on an owner?
  phrasing_ops: 8
  slug: opal-security-owners-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to requests
  name: Opal Security Requests API
  phrasing_intents:
  - id: getRequests
    intent: List access requests
    question: Which access requests have been made in my organization?
  - id: createRequest
    intent: Request access to resources
    question: How do I request temporary access to a resource?
  - id: getRequestsRelay
    intent: List requests with Relay cursor pagination
    question: Can I page through requests with a cursor?
  - id: getRequest
    intent: Get an access request
    question: What are the details of one access request?
  - id: approveRequest
    intent: Approve an access request
    question: How do I approve an access request?
  - id: denyRequest
    intent: Deny an access request
    question: How do I reject an access request?
  - id: getRequestComments
    intent: List comments on an access request
    question: What comments have been left on an access request?
  - id: createRequestComment
    intent: Comment on an access request
    question: How do I comment on an access request?
  phrasing_ops: 8
  slug: opal-security-requests-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to resources
  name: Opal Security Resources API
  phrasing_intents:
  - id: getResources
    intent: List resources in the organization
    question: Which resources exist in my organization?
  - id: updateResources
    intent: Bulk update resources
    question: Can I update many resources in one request?
  - id: createResource
    intent: Create a resource
    question: How do I import a new resource from a remote system?
  - id: get_resource
    intent: Get a resource
    question: What are the details of one resource?
  - id: delete_resource
    intent: Delete a resource
    question: How do I delete a resource?
  - id: get_resource_message_channels
    intent: List audit message channels on a resource
    question: Which audit message channels are attached to a resource?
  - id: set_resource_message_channels
    intent: Set audit message channels on a resource
    question: How do I change where audit messages for a resource go?
  - id: get_resource_visibility
    intent: Get a resource's visibility
    question: Is a resource visible to everyone or only certain groups?
  phrasing_ops: 27
  slug: opal-security-resources-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to sessions
  name: Opal Security Sessions API
  phrasing_intents:
  - id: sessions
    intent: List sessions on a resource
    question: Which sessions have been recorded on a given resource?
  phrasing_ops: 1
  slug: opal-security-sessions-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to tags
  name: Opal Security Tags API
  phrasing_intents:
  - id: get_tag_by_ID
    intent: Get a tag by ID
    question: How do I look up a tag when I know its ID?
  - id: delete_tag_by_ID
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: get_tag
    intent: Get a tag by key and value
    question: How do I find a tag that has a specific key and value?
  - id: create_tag
    intent: Create a tag
    question: How do I create a new tag with a key and value?
  - id: getTags
    intent: List my organization's tags
    question: Which tags have I created in my organization?
  - id: add_user_tag
    intent: Apply a tag to a user
    question: How do I tag a user with a tag?
  - id: remove_user_tag
    intent: Remove a tag from a user
    question: How do I untag a user?
  - id: add_group_tag
    intent: Apply a tag to a group
    question: How do I tag a group with a tag?
  phrasing_ops: 11
  slug: opal-security-tags-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to API tokens
  name: Opal Security Tokens API
  phrasing_intents:
  - id: getTokens
    intent: List first-party API tokens
    question: Which first-party API tokens exist in my organization?
  - id: deleteToken
    intent: Delete a first-party API token
    question: How do I revoke a first-party API token?
  phrasing_ops: 2
  slug: opal-security-tokens-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to UARs
  name: Opal Security Uars API
  phrasing_intents:
  - id: getUARs
    intent: List user access reviews
    question: Which user access reviews have been started in Opal?
  - id: create_uar
    intent: Start a user access review
    question: How do I start a user access review?
  - id: get_uar
    intent: Get a user access review
    question: What are the settings of one user access review?
  phrasing_ops: 3
  slug: opal-security-uars-api
- baseURL: https://api.opal.dev/v1
  baseurl_source: declared
  description: Operations related to users
  name: Opal Security Users API
  phrasing_intents:
  - id: user
    intent: Look up a user by email or user ID
    question: How do I find a user in Opal by their email address?
  - id: getUsers
    intent: List users in the organization
    question: How do I list every user in my organization?
  - id: getRemoteUsers
    intent: List remote users from a third-party provider
    question: How do I list users that were synced in from a third-party identity provider?
  - id: get_user_tags
    intent: List tags applied to a user
    question: Which tags are applied to a particular user?
  phrasing_ops: 4
  slug: opal-security-users-api
artifact_total: 55
asyncapis:
- description: ''
  name: Opal Security Events Webhooks
  slug: opal-security-events-webhooks
collections:
- collection_type: open
  name: Opal access-rules API
  slug: open-opal-security-access-rules-api
- collection_type: open
  name: Opal access-rules apps API
  slug: open-opal-security-apps-api
- collection_type: open
  name: Opal access-rules bundles API
  slug: open-opal-security-bundles-api
- collection_type: open
  name: Opal access-rules configuration-templates API
  slug: open-opal-security-configuration-templates-api
- collection_type: open
  name: Opal access-rules delegations API
  slug: open-opal-security-delegations-api
- collection_type: open
  name: Opal access-rules event-streams API
  slug: open-opal-security-event-streams-api
- collection_type: open
  name: Opal access-rules events API
  slug: open-opal-security-events-api
- collection_type: open
  name: Opal access-rules group-bindings API
  slug: open-opal-security-group-bindings-api
- collection_type: open
  name: Opal access-rules groups API
  slug: open-opal-security-groups-api
- collection_type: open
  name: Opal access-rules idp-group-mappings API
  slug: open-opal-security-idp-group-mappings-api
- collection_type: open
  name: Opal access-rules message-channels API
  slug: open-opal-security-message-channels-api
- collection_type: open
  name: Opal access-rules non-human-identities API
  slug: open-opal-security-non-human-identities-api
- collection_type: open
  name: Opal access-rules on-call-schedules API
  slug: open-opal-security-on-call-schedules-api
- collection_type: open
  name: Opal access-rules opal-queries API
  slug: open-opal-security-opal-queries-api
- collection_type: open
  name: Opal access-rules owners API
  slug: open-opal-security-owners-api
- collection_type: open
  name: Opal access-rules requests API
  slug: open-opal-security-requests-api
- collection_type: open
  name: Opal access-rules resources API
  slug: open-opal-security-resources-api
- collection_type: open
  name: Opal access-rules sessions API
  slug: open-opal-security-sessions-api
- collection_type: open
  name: Opal access-rules tags API
  slug: open-opal-security-tags-api
- collection_type: open
  name: Opal access-rules tokens API
  slug: open-opal-security-tokens-api
- collection_type: open
  name: Opal access-rules uars API
  slug: open-opal-security-uars-api
- collection_type: open
  name: Opal access-rules users API
  slug: open-opal-security-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/opal-security/plans/opal-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opal-security-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/opal-security/capabilities/opal-security-capability-edges.yml
  title: Opal Security Business Capability Map
  type: CapabilityMap
  url: capabilities/opal-security-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/opal-security/overlays/opal-security-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opal-security-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/opal-security/security/opal-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opal-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opal-security/authentication/opal-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opal-security-authentication.yml
- group: agent
  href: https://artifacts.apis.io/opal-security/llms/opal-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opal-security-llms.txt
- group: build
  href: https://artifacts.apis.io/opal-security/packages/opal-security-packages.yml
  title: ''
  type: Packages
  url: packages/opal-security-packages.yml
- group: build
  href: https://artifacts.apis.io/opal-security/packages/opal-security-packages.yml
  title: ''
  type: SDKs
  url: packages/opal-security-packages.yml
- group: agent
  href: https://artifacts.apis.io/opal-security/mcp/opal-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opal-security-mcp.yml
- group: build
  href: https://artifacts.apis.io/opal-security/cli/opal-security-cli.yml
  title: ''
  type: CLI
  url: cli/opal-security-cli.yml
- group: operate
  href: https://artifacts.apis.io/opal-security/changelog/opal-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opal-security-changelog.yml
- group: design
  href: https://artifacts.apis.io/opal-security/lifecycle/opal-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opal-security-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opal.dev/
- group: design
  href: https://artifacts.apis.io/opal-security/conformance/opal-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opal-security-conformance.yml
- group: auth
  href: https://artifacts.apis.io/opal-security/security/opal-security-trust-center.yml
  title: ''
  type: Compliance
  url: security/opal-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opal-security/security/opal-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opal-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opal-security/security/opal-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opal-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opal-security/security/opal-security-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opal-security-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/opal-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://opal.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.opal.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opal.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opal.dev/api-reference/access-rules/get-access-rules
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opal.dev/
- group: operate
  title: ''
  type: Changelog
  url: https://docs.opal.dev/changelog/changelog
- group: company
  title: ''
  type: Blog
  url: https://opal.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://opal.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opalsecurity
- group: start
  title: ''
  type: SignUp
  url: https://app.opal.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opal.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opal.dev/privacy-policy
- group: other
  href: https://artifacts.apis.io/opal-security/compliance/opal-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/opal-security-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opalsecurity/claude-skills
created: '2026-07-17'
description: 'Opal Security (legal entity Perma Security, Inc.) is a next-generation access management and identity security platform that gives enterprises comprehensive visibility into access across their systems, orchestrates just-in-time and least-privilege access, designs intelligent access policies, and automates user access reviews (UARs). Opal exposes a RESTful API at https://api.opal.dev/v1 covering apps, resources, groups, users, bundles, access requests, access rules, owners, events, event streaming, sessions, and tokens, plus official SDKs (Python, Go), a CLI, a Terraform provider, and three hosted Model Context Protocol (MCP) servers for AI agents. Backed by Greylock. Sector: cybersecurity.'
finops:
- has_sources: true
  method: derived
  name: Opal Security Finops
  primary_unit: ''
  service_category: ''
  slug: opal-security-finops
  template: true
image: https://framerusercontent.com/images/HHjnsz66kJwSMAe0rpzp3eREB2k.png
layout: provider
mcp_servers:
- description: Opal Security hosts three specialized, self-hosted Model Context Protocol (MCP) servers that let AI agents interact with the Opal access-management platform through its REST API. All servers use strea
  name: Opal Security MCP Server
  slug: opal-security-mcp-yml
modified: '2026-07-20'
name: Opal Security
nav: Providers
network: true
overview: 'Opal Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Access Rules API, Apps API, Bundles API, and 19 more. Tagged areas include Company, Cybersecurity, Identity and Access Management, Least Privilege, and Access Reviews.


  The Opal Security catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Opal Security''s developer surface includes authentication, CLI, changelog, documentation, API reference, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: Opal Security Plans Pricing
  plan_count: 0
  slug: opal-security-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Opal Security API Rules
  rule_count: 66
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 11
  slug: opal-security-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.39
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 65.3
    developer_ergonomics: 73.7
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 54.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/opal-security/opal-security-2026-08-07T190441.png
security:
- kind: authentication
  name: Opal Security Authentication
  slug: opal-security-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Opal Security Domain Security
  slug: opal-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opal Security Vulnerability Disclosure
  slug: opal-security-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Opal Security Trust Center
  slug: opal-security-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: opal-access-request
  slug: opal-security-access-request
  url: https://artifacts.apis.io/opal-security/skills/opal-security-access-request.md
- name: sox-uar
  slug: opal-security-sox-uar
  url: https://artifacts.apis.io/opal-security/skills/opal-security-sox-uar.md
slug: opal-security
tags:
- Company
- Cybersecurity
- Identity and Access Management
- Least Privilege
- Access Reviews
- Security
website: https://opal.dev/
---
