---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: ZeroTier Agentic Access
  operation_count: 34
  slug: zerotier-agentic-access
  summary_line: 34 operations · 14 acting
api_count: 2
apis:
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  description: The controller API from ZeroTier — 6 operation(s) for controller.
  name: ZeroTier Controller API
  phrasing_intents:
  - id: getControllerStatus
    intent: Check the ZeroTier controller status
    question: Is the ZeroTier controller running?
  - id: getControllerNetworks
    intent: List networks hosted by the controller
    question: Which ZeroTier networks does this controller host?
  - id: getControllerNetwork
    intent: Get details of a hosted network
    question: What are the settings of a network hosted by my controller?
  - id: setControllerNetwork
    intent: Create or update a hosted network
    question: How do I create a new network hosted by my controller?
  - id: generateControllerNetwork
    intent: Create a hosted network with a random ID
    question: Can my controller generate a new hosted network ID at random?
  - id: getControllerNetworkMembers
    intent: List members of a hosted network
    question: Who is connected to a hosted network on my controller?
  - id: getControllerNetworkMember
    intent: Get a member of a hosted network
    question: What is the status of one node on a hosted network?
  phrasing_ops: 7
  slug: zerotier-controller-api
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  description: Network operations
  name: ZeroTier Network API
  phrasing_intents:
  - id: getNetworkList
    intent: List networks I can access
    question: Which ZeroTier networks do I have access to?
  - id: newNetwork
    intent: Create a new network
    question: How do I create a brand new ZeroTier network?
  - id: getNetworkByID
    intent: Get a network's details
    question: What are the details of one specific network?
  - id: updateNetwork
    intent: Update a network's configuration
    question: How do I change the rules or description of an existing network?
  - id: deleteNetwork
    intent: Delete a network
    question: How do I delete a network I no longer need?
  phrasing_ops: 5
  slug: zerotier-network-api
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  description: Network member operations
  name: ZeroTier Network Member API
  phrasing_intents:
  - id: getNetworkMemberList
    intent: List members on a network
    question: Who is connected to my ZeroTier network right now?
  - id: getNetworkMember
    intent: Get one member of a network
    question: What is the status of a specific node on my network?
  - id: updateNetworkMember
    intent: Rename or hide a network member
    question: How do I rename a node on my network?
  - id: deleteNetworkMember
    intent: Remove a member from a network
    question: How do I remove a node from my network?
  phrasing_ops: 4
  slug: zerotier-network-member-api
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  description: 'Organization management. Note: Organizations require a paid account and cannot be created via the API'
  name: ZeroTier Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Get my organization
    question: Which ZeroTier organization am I signed in to?
  - id: getOrganizationByID
    intent: Get an organization by ID
    question: How do I look up an organization when I know its ID?
  - id: getOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: getOrganizationInvitationList
    intent: List pending organization invitations
    question: Which invitations have been sent to my organization?
  - id: inviteUserByEmail
    intent: Invite a user to my organization
    question: How do I invite someone to join my organization by email?
  - id: getInvitationByID
    intent: Get an organization invitation
    question: What are the details of a specific organization invitation?
  - id: acceptInvitation
    intent: Accept an organization invitation
    question: How do I accept an invitation to join an organization?
  - id: declineInvitation
    intent: Decline an organization invitation
    question: How do I turn down an invitation to join an organization?
  phrasing_ops: 8
  slug: zerotier-organizations-api
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  description: peer status
  name: ZeroTier Peer API
  phrasing_intents:
  - id: getPeers
    intent: List all peers on the network
    question: Which peers are connected to my ZeroTier network?
  - id: getPeer
    intent: Get a peer by node ID
    question: What is the status of a specific peer on my network?
  phrasing_ops: 2
  slug: zerotier-peer-api
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  description: status
  name: ZeroTier Status API
  phrasing_intents:
  - id: getStatus
    intent: Get the status of the ZeroTier node
    question: Is my ZeroTier node running and connected?
  phrasing_ops: 1
  slug: zerotier-status-api
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  description: User management operations
  name: ZeroTier User API
  phrasing_intents:
  - id: getUserByID
    intent: Get a user's record
    question: What are the details of a user in ZeroTier Central?
  - id: updateUserByID
    intent: Update a user's display name or SMS number
    question: How do I change a user's display name?
  - id: deleteUserByID
    intent: Delete a user and all their networks
    question: What happens to a user's networks when I delete them?
  - id: addAPIToken
    intent: Add an API token for a user
    question: How do I generate a new API token for a user?
  - id: deleteAPIToken
    intent: Delete an API token from a user
    question: How do I revoke an API token a user owns?
  phrasing_ops: 5
  slug: zerotier-user-api
- baseURL: https://api.zerotier.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Utility endpoints
  name: ZeroTier Util API
  phrasing_intents:
  - id: getStatus
    intent: Get the status of my ZeroTier account
    question: Is my ZeroTier account currently active?
  - id: getRandomToken
    intent: Generate a random 32-character API token
    question: How do I generate a new 32-character API key for ZeroTier?
  phrasing_ops: 2
  slug: zerotier-util-api
artifact_total: 36
asyncapis:
- description: ''
  name: Zerotier Webhooks
  slug: zerotier-webhooks
collections:
- collection_type: postman
  name: ZeroTier Central controller API
  slug: postman-zerotier-controller-api
- collection_type: postman
  name: ZeroTier Central controller network API
  slug: postman-zerotier-network-api
- collection_type: postman
  name: ZeroTier Central controller network-member API
  slug: postman-zerotier-network-member-api
- collection_type: postman
  name: ZeroTier Central controller organizations API
  slug: postman-zerotier-organizations-api
- collection_type: postman
  name: ZeroTier Central controller peer API
  slug: postman-zerotier-peer-api
- collection_type: postman
  name: ZeroTier Central controller status API
  slug: postman-zerotier-status-api
- collection_type: postman
  name: ZeroTier Central controller user API
  slug: postman-zerotier-user-api
- collection_type: postman
  name: ZeroTier Central controller util API
  slug: postman-zerotier-util-api
- collection_type: open
  name: ZeroTier Central controller API
  slug: open-zerotier-controller-api
- collection_type: open
  name: ZeroTier Central controller network API
  slug: open-zerotier-network-api
- collection_type: open
  name: ZeroTier Central controller network-member API
  slug: open-zerotier-network-member-api
- collection_type: open
  name: ZeroTier Central controller organizations API
  slug: open-zerotier-organizations-api
- collection_type: open
  name: ZeroTier Central controller peer API
  slug: open-zerotier-peer-api
- collection_type: open
  name: ZeroTier Central controller status API
  slug: open-zerotier-status-api
- collection_type: open
  name: ZeroTier Central controller user API
  slug: open-zerotier-user-api
- collection_type: open
  name: ZeroTier Central controller util API
  slug: open-zerotier-util-api
common:
- group: commercial
  href: https://artifacts.apis.io/zerotier/plans/zerotier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zerotier-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zerotier/capabilities/zerotier-capability-edges.yml
  title: ZeroTier Business Capability Map
  type: CapabilityMap
  url: capabilities/zerotier-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zerotier/overlays/zerotier-central-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zerotier-central-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zerotier/overview
- group: agent
  href: https://artifacts.apis.io/zerotier/agentic-access/zerotier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zerotier-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zerotier/security/zerotier-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zerotier-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zerotier/security/zerotier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerotier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zerotier/authentication/zerotier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zerotier-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.zerotier.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zerotier.com/enterprise/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zerotier.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zerotier.com/api/central/new/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zerotier.com/start/
- group: start
  title: ''
  type: Quickstart
  url: https://docs.zerotier.com/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://www.zerotier.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.zerotier.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zerotier
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zerotier.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://my.zerotier.com/
- group: start
  title: ''
  type: Login
  url: https://my.zerotier.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zerotier.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zerotier.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zerotier.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zerotier.com
- group: auth
  title: ''
  type: Compliance
  url: https://docs.zerotier.com/security/
- group: auth
  title: ''
  type: Security
  url: https://docs.zerotier.com/security/
- group: auth
  href: https://artifacts.apis.io/zerotier/security/zerotier-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zerotier-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zerotier.com/changelog/
- group: operate
  title: ''
  type: SLA
  url: https://www.zerotier.com/sla/
- group: other
  title: ''
  type: Glossary
  url: https://www.zerotier.com/glossary/
- group: build
  href: https://artifacts.apis.io/zerotier/packages/zerotier-packages.yml
  title: ''
  type: Packages
  url: packages/zerotier-packages.yml
- group: build
  href: https://artifacts.apis.io/zerotier/packages/zerotier-packages.yml
  title: ''
  type: SDKs
  url: packages/zerotier-packages.yml
- group: build
  href: https://artifacts.apis.io/zerotier/cli/zerotier-cli.yml
  title: ''
  type: CLI
  url: cli/zerotier-cli.yml
- group: agent
  href: https://artifacts.apis.io/zerotier/mcp/zerotier-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zerotier-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zerotier/llms/zerotier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerotier-llms.txt
- group: design
  href: https://artifacts.apis.io/zerotier/conformance/zerotier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zerotier-conformance.yml
- group: design
  href: https://artifacts.apis.io/zerotier/errors/zerotier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zerotier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zerotier/lifecycle/zerotier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zerotier-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zerotier/lifecycle/zerotier-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zerotier-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zerotier/conventions/zerotier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zerotier-conventions.yml
- group: design
  href: https://artifacts.apis.io/zerotier/data-model/zerotier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zerotier-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zerotier/changelog/zerotier-changelog.yml
  title: ZeroTier Changelog (artifact)
  type: ChangeLog
  url: changelog/zerotier-changelog.yml
- group: design
  href: https://artifacts.apis.io/zerotier/asyncapi/zerotier-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zerotier-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zerotier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/zerotier/terms/zerotier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zerotier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zerotier/privacy/zerotier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zerotier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zerotier/compliance/zerotier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zerotier-compliance.yml
- group: other
  href: https://artifacts.apis.io/zerotier/eligibility/zerotier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zerotier-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zerotier/ai-preferences/zerotier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zerotier-ai-preferences.yml
created: '2026-07-17'
description: ZeroTier, Inc. builds a software-defined networking (SDN) overlay that securely connects devices, servers, clouds, and networks anywhere in the world as if they were on the same local LAN, without the complexity of traditional VPNs, port forwarding, or firewall changes. The platform combines a peer-to-peer, end-to-end encrypted transport with a hosted control plane (ZeroTier Central) for network, member, organization, and access management. Developers automate ZeroTier through the hosted Central API (create and manage virtual networks, authorize members, set flow rules and IAM), the local ZeroTier One Service/Client API on each node, a Terraform provider, first-party client libraries, webhooks for real-time organization events, and a growing focus on post-quantum ("ZeroTier Quantum") secure networking.
finops:
- has_sources: true
  method: derived
  name: ZeroTier Finops
  primary_unit: subscription
  service_category: ''
  slug: zerotier-finops
  template: false
image: https://avatars.githubusercontent.com/u/4173285?v=4
layout: provider
modified: '2026-07-21'
name: ZeroTier
nav: Providers
network: true
overview: 'ZeroTier publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Controller API, Network API, Network Member API, and 5 more. Tagged areas include Company, Networking, Software Defined Networking, SDN, and VPN.


  The ZeroTier catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ZeroTier''s developer surface includes authentication, documentation, API reference, getting-started guide, quickstart, support, engineering blog, and 42 more developer resources.'
plans:
- name: ZeroTier Plans Pricing
  plan_count: 5
  slug: zerotier-plans-pricing
- name: ZeroTier Price Estimates
  plan_count: 0
  slug: zerotier-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ZeroTier API Rules
  rule_count: 62
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 8
  slug: zerotier-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.6
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 56.5
    developer_ergonomics: 75.0
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/zerotier/zerotier-2026-08-17T083100.png
security:
- kind: authentication
  name: ZeroTier Authentication
  slug: zerotier-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ZeroTier Domain Security
  slug: zerotier-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ZeroTier Vulnerability Disclosure
  slug: zerotier-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: ZeroTier Trust Center
  slug: zerotier-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: Create a ZeroTier network and authorize a member
  slug: zerotier-create-network-and-authorize-member
  url: https://artifacts.apis.io/zerotier/skills/zerotier-create-network-and-authorize-member.md
- name: Manage a ZeroTier organization and its members
  slug: zerotier-manage-organization-members
  url: https://artifacts.apis.io/zerotier/skills/zerotier-manage-organization-members.md
slug: zerotier
tags:
- Company
- Networking
- Software Defined Networking
- SDN
- VPN
- Security
- Connectivity
- Overlay Network
- Zero Trust
- Infrastructure
website: https://www.zerotier.com/
---
