---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: OpenStack Agentic Access
  operation_count: 41
  slug: openstack-agentic-access
  summary_line: 41 operations · 19 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Neutron provides networking as a service, exposing endpoints for networks, subnets, ports, routers, floating IPs, security groups, load balancers, firewalls, and VPN-as-a-Service.
  name: OpenStack Networking (Neutron) API
  slug: neutron
- description: Cinder provides persistent block-level storage volumes that can be attached to Nova instances. The v3 API exposes endpoints for volumes, snapshots, backups, volume types, attachments, transfers, and q
  name: OpenStack Block Storage (Cinder) API
  slug: cinder
- description: Swift is the OpenStack object storage service. The API exposes endpoints for accounts, containers, and objects with eventual- consistency replication, large-object support, and configurable access con
  name: OpenStack Object Storage (Swift) API
  slug: swift
- description: Glance manages disk and server images. The v2 API exposes endpoints for images, image members, image tags, image data upload/download, tasks, schemas, and metadata definitions.
  name: OpenStack Image (Glance) API
  slug: glance
- description: Heat is the OpenStack orchestration service that manages infrastructure-as-code deployments via HOT (Heat Orchestration Template) and AWS CloudFormation-compatible templates. The API exposes endpoints
  name: OpenStack Orchestration (Heat) API
  slug: heat
- description: Octavia provides Load Balancing as a Service. The v2 API exposes endpoints for load balancers, listeners, pools, members, health monitors, L7 policies and rules, and TLS containers.
  name: OpenStack Load Balancer (Octavia) API
  slug: octavia
- description: Designate is the OpenStack DNS-as-a-Service. The v2 API exposes endpoints for zones, recordsets, pools, transfers, and TSIG keys.
  name: OpenStack DNS (Designate) API
  slug: designate
- description: Trove is the OpenStack Database-as-a-Service that provisions and manages database instances (MySQL, PostgreSQL, MongoDB, Redis, MariaDB, Cassandra, etc.) on top of OpenStack.
  name: OpenStack Database (Trove) API
  slug: trove
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Domain management for multi-tenancy.
  name: OpenStack Domains API
  phrasing_intents:
  - id: listDomains
    intent: List identity domains
    question: Which identity domains exist in my OpenStack cloud?
  - id: createDomain
    intent: Create an identity domain
    question: How do I create a new domain for users and projects?
  phrasing_ops: 2
  slug: openstack-domains-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Service endpoint URLs per region and interface.
  name: OpenStack Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List service endpoints
    question: Which endpoints are registered for my OpenStack services?
  - id: createEndpoint
    intent: Register a service endpoint
    question: How do I add a new endpoint for a service I deployed?
  phrasing_ops: 2
  slug: openstack-endpoints-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Compute instance flavors.
  name: OpenStack Flavors API
  phrasing_intents:
  - id: listFlavors
    intent: List available flavors
    question: Which flavors are available to launch instances with?
  - id: listFlavorsDetail
    intent: List flavors with details
    question: What RAM, disk and CPU does each flavor have?
  - id: getFlavor
    intent: Get a flavor
    question: How much RAM and disk does a specific flavor have?
  phrasing_ops: 3
  slug: openstack-flavors-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Group management.
  name: OpenStack Groups API
  phrasing_intents:
  - id: listGroups
    intent: List identity groups
    question: Which user groups exist in my OpenStack identity domain?
  - id: createGroup
    intent: Create a group
    question: How do I create a new group for organizing users?
  phrasing_ops: 2
  slug: openstack-groups-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Image references.
  name: OpenStack Images API
  phrasing_intents:
  - id: listImagesProxy
    intent: List images (proxied to Glance)
    question: Which images are available in my OpenStack cloud?
  phrasing_ops: 1
  slug: openstack-images-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: SSH key pair management.
  name: OpenStack Keypairs API
  phrasing_intents:
  - id: listKeypairs
    intent: List my SSH key pairs
    question: Which SSH keys have I uploaded to my OpenStack account?
  - id: createKeypair
    intent: Create or import an SSH key pair
    question: How do I upload an existing SSH public key to OpenStack?
  - id: getKeypair
    intent: Get an SSH key pair
    question: What public key is stored under a given key pair name?
  - id: deleteKeypair
    intent: Delete an SSH key pair
    question: How do I remove an SSH key pair I no longer use?
  phrasing_ops: 4
  slug: openstack-keypairs-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Project (tenant) management.
  name: OpenStack Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects exist in my OpenStack cloud?
  - id: createProject
    intent: Create a project
    question: How do I create a new project for a team?
  - id: getProject
    intent: Get a project
    question: How do I look up one project by ID?
  - id: updateProject
    intent: Update a project
    question: How do I rename an existing project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project I no longer need?
  phrasing_ops: 5
  slug: openstack-projects-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Role definitions and assignments.
  name: OpenStack Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles
    question: What roles are defined in Keystone?
  - id: createRole
    intent: Create a role
    question: How do I define a new role for users to be assigned?
  - id: listRoleAssignments
    intent: List role assignments
    question: Which users have which roles on a project?
  phrasing_ops: 3
  slug: openstack-roles-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Lifecycle actions on servers.
  name: OpenStack Server Actions API
  phrasing_intents:
  - id: serverAction
    intent: Perform an action on a server
    question: How do I reboot a server?
  phrasing_ops: 1
  slug: openstack-server-actions-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Compute instance management.
  name: OpenStack Servers API
  phrasing_intents:
  - id: listServers
    intent: List all servers
    question: Which virtual machines are running in my OpenStack cloud?
  - id: createServer
    intent: Create a server
    question: How do I launch a new virtual machine?
  - id: listServersDetail
    intent: List servers with full details
    question: Can I see the full details of every server, including status and addresses?
  - id: getServer
    intent: Get a server
    question: What is the current state of one server?
  - id: updateServer
    intent: Update a server
    question: Can I rename a server or change its metadata?
  - id: deleteServer
    intent: Delete a server
    question: How do I shut down and delete a virtual machine?
  phrasing_ops: 6
  slug: openstack-servers-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Service catalog entries.
  name: OpenStack Services API
  phrasing_intents:
  - id: listServices
    intent: List services in the service catalog
    question: Which services are registered in the OpenStack service catalog?
  - id: createService
    intent: Register a new service in the catalog
    question: How do I add a new service to the service catalog?
  phrasing_ops: 2
  slug: openstack-services-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: Issue and validate authentication tokens.
  name: OpenStack Tokens API
  phrasing_intents:
  - id: issueToken
    intent: Issue a scoped or unscoped token
    question: How do I get a scoped token for a project?
  - id: validateToken
    intent: Check whether a token is valid
    question: Is my current authentication token still valid?
  - id: checkToken
    intent: Check a token without a body
    question: Can I check a token's status with no response body?
  - id: revokeToken
    intent: Revoke a token
    question: How do I revoke a token I issued?
  phrasing_ops: 4
  slug: openstack-tokens-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: User management.
  name: OpenStack Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Which users exist in my OpenStack identity domain?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my OpenStack domain?
  - id: getUser
    intent: Get a user
    question: What are the details of one user account?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's name or email?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my domain?
  phrasing_ops: 5
  slug: openstack-users-api
- baseURL: https://{keystone-host}:5000/v3
  baseurl_source: declared
  description: API version discovery.
  name: OpenStack Versions API
  phrasing_intents:
  - id: listVersions
    intent: List the Compute API versions
    question: Which versions of the OpenStack Compute API are available?
  phrasing_ops: 1
  slug: openstack-versions-api
artifact_total: 47
collections:
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains API
  slug: open-openstack-domains-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Endpoints API
  slug: open-openstack-endpoints-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Flavors API
  slug: open-openstack-flavors-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Groups API
  slug: open-openstack-groups-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Images API
  slug: open-openstack-images-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Keypairs API
  slug: open-openstack-keypairs-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3
  slug: open-openstack-keystone
- collection_type: open
  name: OpenStack Compute (Nova) API
  slug: open-openstack-nova
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Projects API
  slug: open-openstack-projects-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Roles API
  slug: open-openstack-roles-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Server Actions API
  slug: open-openstack-server-actions-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Servers API
  slug: open-openstack-servers-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Services API
  slug: open-openstack-services-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Tokens API
  slug: open-openstack-tokens-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Users API
  slug: open-openstack-users-api
- collection_type: open
  name: OpenStack Identity (Keystone) API v3 Domains Versions API
  slug: open-openstack-versions-api
common:
- group: commercial
  href: https://artifacts.apis.io/openstack/plans/openstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openstack/rate-limits/openstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openstack/finops/openstack-finops.yml
  title: ''
  type: FinOps
  url: finops/openstack-finops.yml
- group: other
  href: https://artifacts.apis.io/openstack/capabilities/openstack-capability-edges.yml
  title: OpenStack Business Capability Map
  type: CapabilityMap
  url: capabilities/openstack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openstack/agentic-access/openstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openstack/security/openstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openstack/authentication/openstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openstack-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openstack
- group: company
  title: OpenStack
  type: Website
  url: https://www.openstack.org/
- group: start
  title: Documentation Portal
  type: Portal
  url: https://docs.openstack.org/
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.openstack.org/api-ref/
- group: start
  title: API Quick Start
  type: GettingStarted
  url: https://docs.openstack.org/api-quick-start/
- group: operate
  title: Community
  type: Community
  url: https://www.openstack.org/community/
- group: company
  title: Blog
  type: Blog
  url: https://www.openstack.org/blog/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/openstack
- group: build
  title: OpenDev Source
  type: SourceCode
  url: https://opendev.org/openstack
- group: commercial
  title: Legal
  type: TermsOfService
  url: https://www.openstack.org/legal/
- group: commercial
  title: Apache 2.0 License
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: other
  title: Open Infrastructure Foundation
  type: Organization
  url: https://www.openstack.org/foundation/
- group: build
  title: ''
  type: Integrations
  url: https://www.openstack.org/marketplace
created: '2025-01-01'
description: Open source cloud computing platform for building and managing public and private clouds, providing infrastructure as a service (IaaS) through a set of interrelated services including Compute (Nova), Object Storage (Swift), Block Storage (Cinder), Networking (Neutron), Identity (Keystone), Image (Glance), Orchestration (Heat), Database (Trove), DNS (Designate), and Load Balancer (Octavia). Each service exposes its own REST API; clients authenticate against Keystone and use the returned service catalog to discover per-region endpoints for the remaining services.
finops:
- has_sources: true
  method: generated
  name: OpenStack Finops
  primary_unit: ''
  service_category: Infrastructure / IaaS
  slug: openstack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openstack.png
json_schemas:
- name: OpenStack Nova Server
  property_count: 20
  slug: openstack-server
jsonld:
- class_count: 6
  name: Openstack Context
  property_count: 0
  slug: openstack-context
layout: provider
modified: '2026-05-19'
name: OpenStack
nav: Providers
network: true
overview: 'OpenStack publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Domains API, Endpoints API, Flavors API, and 19 more. Tagged areas include OpenStack, Cloud Platform, Infrastructure-as-a-Service, Open Source, and Virtualization.


  The OpenStack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenStack''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: OpenStack Plans Pricing
  plan_count: 1
  slug: openstack-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: OpenStack Rate Limits
  slug: openstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenStack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: openstack-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.7
    catalog_earned_first_party: 0.0
    catalog_gap: 57.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 61.6
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openstack/openstack-2026-06-20T191039.png
security:
- kind: authentication
  name: OpenStack Authentication
  slug: openstack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenStack Domain Security
  slug: openstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openstack
tags:
- OpenStack
- Cloud Platform
- Infrastructure-as-a-Service
- Open Source
- Virtualization
- Linux Foundation
website: https://www.openstack.org/
---
