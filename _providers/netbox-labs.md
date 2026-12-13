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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The authentication-check API from NetBox Labs — 1 operation(s) for authentication-check.
  name: NetBox Labs Authentication Check API
  phrasing_intents:
  - id: authentication_check_retrieve
    intent: Check who I am authenticated as
    question: Which user is my current token authenticated as?
  phrasing_ops: 1
  slug: netbox-labs-authentication-check-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The circuits API from NetBox Labs — 24 operation(s) for circuits.
  name: NetBox Labs Circuits API
  slug: netbox-labs-circuits-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The core API from NetBox Labs — 21 operation(s) for core.
  name: NetBox Labs Core API
  phrasing_intents:
  - id: core_background_queues_retrieve
    intent: List RQ background queues
    question: Which RQ queues are running background jobs?
  - id: core_background_queues_retrieve_by_name
    intent: List an RQ queue's jobs
    question: What jobs are sitting in a named RQ queue?
  - id: core_background_tasks_retrieve
    intent: List RQ background tasks
    question: What background tasks are queued or running on RQ?
  - id: core_background_tasks_retrieve_by_id
    intent: Get details of one background task
    question: What state is a specific RQ task in?
  - id: core_background_tasks_delete_create
    intent: Delete an RQ task
    question: How do I delete an RQ task that is stuck?
  - id: core_background_tasks_enqueue_create
    intent: Enqueue a background task
    question: How do I queue a background task to run later?
  - id: core_background_tasks_requeue_create
    intent: Requeue an RQ task
    question: How do I put a failed RQ task back into the queue?
  - id: core_background_tasks_stop_create
    intent: Stop an RQ task
    question: Can I stop a running RQ task?
  phrasing_ops: 28
  slug: netbox-labs-core-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The dcim API from NetBox Labs — 103 operation(s) for dcim.
  name: NetBox Labs Dcim API
  slug: netbox-labs-dcim-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The extras API from NetBox Labs — 49 operation(s) for extras.
  name: NetBox Labs Extras API
  slug: netbox-labs-extras-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The ipam API from NetBox Labs — 41 operation(s) for ipam.
  name: NetBox Labs Ipam API
  slug: netbox-labs-ipam-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The schema API from NetBox Labs — 1 operation(s) for schema.
  name: NetBox Labs Schema API
  phrasing_intents:
  - id: schema_retrieve
    intent: Get the API's OpenAPI schema
    question: Where can I download the OpenAPI schema for the NetBox API?
  phrasing_ops: 1
  slug: netbox-labs-schema-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The status API from NetBox Labs — 1 operation(s) for status.
  name: NetBox Labs Status API
  phrasing_intents:
  - id: status_retrieve
    intent: Get NetBox's operational status
    question: Is NetBox up and running right now?
  phrasing_ops: 1
  slug: netbox-labs-status-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The tenancy API from NetBox Labs — 12 operation(s) for tenancy.
  name: NetBox Labs Tenancy API
  slug: netbox-labs-tenancy-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The users API from NetBox Labs — 14 operation(s) for users.
  name: NetBox Labs Users API
  phrasing_intents:
  - id: users_config_retrieve
    intent: Get my own user config
    question: How do I read my own user config settings?
  - id: users_groups_list
    intent: List user groups
    question: Which user groups exist in NetBox?
  - id: users_groups_create
    intent: Create a user group
    question: How do I create a new group to organize user access?
  - id: users_groups_bulk_update
    intent: Replace a list of user groups
    question: Can I overwrite several user groups in one request?
  - id: users_groups_bulk_partial_update
    intent: Patch a list of user groups
    question: Can I partially update several user groups at once?
  - id: users_groups_bulk_destroy
    intent: Delete a list of user groups
    question: Can I delete several user groups in one request?
  - id: users_groups_retrieve
    intent: Get a user group
    question: What permissions does a particular user group have?
  - id: users_groups_update
    intent: Replace a user group
    question: How do I fully replace a user group's name and permissions?
  phrasing_ops: 56
  slug: netbox-labs-users-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The virtualization API from NetBox Labs — 15 operation(s) for virtualization.
  name: NetBox Labs Virtualization API
  phrasing_intents:
  - id: virtualization_cluster_groups_list
    intent: List virtualization cluster groups
    question: Which virtualization cluster groups exist?
  - id: virtualization_cluster_groups_create
    intent: Create virtualization cluster groups
    question: How do I create a new virtualization cluster group?
  - id: virtualization_cluster_groups_bulk_update
    intent: Bulk update virtualization cluster groups
    question: Can I update many virtualization cluster groups in one request?
  - id: virtualization_cluster_groups_bulk_partial_update
    intent: Patch many cluster groups at once
    question: Can I update several cluster groups in a single request?
  - id: virtualization_cluster_groups_bulk_destroy
    intent: Bulk delete virtualization cluster groups
    question: Can I delete many virtualization cluster groups in one request?
  - id: virtualization_cluster_groups_retrieve
    intent: Get a virtualization cluster group
    question: What is the description and owner of one virtualization cluster group?
  - id: virtualization_cluster_groups_update
    intent: Replace a virtualization cluster group
    question: How do I fully replace a virtualization cluster group's name and slug?
  - id: virtualization_cluster_groups_partial_update
    intent: Change fields of a virtualization cluster group
    question: Can I rename a virtualization cluster group without touching its other fields?
  phrasing_ops: 64
  slug: netbox-labs-virtualization-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The vpn API from NetBox Labs — 20 operation(s) for vpn.
  name: NetBox Labs Vpn API
  phrasing_intents:
  - id: vpn_ike_policies_list
    intent: List IPsec IKE policies
    question: What IKE policies exist for IPsec site-to-site VPNs?
  - id: vpn_ike_policies_create
    intent: Create IKE policies
    question: How do I add new IKE policies for IPsec VPNs?
  - id: vpn_ike_policies_bulk_update
    intent: Bulk update IKE policies
    question: Can I replace several IKE policies in one request?
  - id: vpn_ike_policies_bulk_partial_update
    intent: Bulk patch IKE policies
    question: Can I change only some fields of several IKE policies?
  - id: vpn_ike_policies_bulk_destroy
    intent: Bulk delete IKE policies
    question: Can I delete several IKE policies at once?
  - id: vpn_ike_policies_retrieve
    intent: Get an IKE policy
    question: What proposals and pre-shared key does a specific IKE policy use?
  - id: vpn_ike_policies_update
    intent: Replace an IKE policy
    question: How do I fully replace an IKE policy's proposals and pre-shared key?
  - id: vpn_ike_policies_partial_update
    intent: Update an IPsec IKE policy
    question: Can I rename an existing IKE policy?
  phrasing_ops: 90
  slug: netbox-labs-vpn-api
- baseURL: https://demo.netbox.dev/api/
  baseurl_source: declared
  description: The wireless API from NetBox Labs — 6 operation(s) for wireless.
  name: NetBox Labs Wireless API
  phrasing_intents:
  - id: wireless_wireless_lan_groups_list
    intent: List wireless LAN groups
    question: Which wireless LAN groups are defined in NetBox?
  - id: wireless_wireless_lan_groups_create
    intent: Create wireless LAN groups
    question: How do I create a new wireless LAN group?
  - id: wireless_wireless_lan_groups_bulk_update
    intent: Bulk update wireless LAN groups
    question: Can I update many wireless LAN groups in one request?
  - id: wireless_wireless_lan_groups_bulk_partial_update
    intent: Partially update many wireless LAN groups
    question: Is there a way to patch a batch of wireless LAN group records with partial changes?
  - id: wireless_wireless_lan_groups_bulk_destroy
    intent: Bulk delete wireless LAN groups
    question: Can I delete many wireless LAN groups at once?
  - id: wireless_wireless_lan_groups_retrieve
    intent: Get a wireless LAN group
    question: What are the details of one wireless LAN group?
  - id: wireless_wireless_lan_groups_update
    intent: Update a wireless LAN group
    question: How do I rename or re-parent a wireless LAN group?
  - id: wireless_wireless_lan_groups_partial_update
    intent: Rename or move a wireless LAN group
    question: Can I rename a wireless LAN group or move it under a different parent?
  phrasing_ops: 27
  slug: netbox-labs-wireless-api
artifact_total: 36
collections:
- collection_type: open
  name: NetBox REST authentication-check API
  slug: open-netbox-labs-authentication-check-api
- collection_type: open
  name: NetBox REST authentication-check circuits API
  slug: open-netbox-labs-circuits-api
- collection_type: open
  name: NetBox REST authentication-check core API
  slug: open-netbox-labs-core-api
- collection_type: open
  name: NetBox REST authentication-check dcim API
  slug: open-netbox-labs-dcim-api
- collection_type: open
  name: NetBox REST authentication-check extras API
  slug: open-netbox-labs-extras-api
- collection_type: open
  name: NetBox REST authentication-check ipam API
  slug: open-netbox-labs-ipam-api
- collection_type: open
  name: NetBox REST authentication-check schema API
  slug: open-netbox-labs-schema-api
- collection_type: open
  name: NetBox REST authentication-check status API
  slug: open-netbox-labs-status-api
- collection_type: open
  name: NetBox REST authentication-check tenancy API
  slug: open-netbox-labs-tenancy-api
- collection_type: open
  name: NetBox REST authentication-check users API
  slug: open-netbox-labs-users-api
- collection_type: open
  name: NetBox REST authentication-check virtualization API
  slug: open-netbox-labs-virtualization-api
- collection_type: open
  name: NetBox REST authentication-check vpn API
  slug: open-netbox-labs-vpn-api
- collection_type: open
  name: NetBox REST authentication-check wireless API
  slug: open-netbox-labs-wireless-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://netboxlabs.com/feed/
- group: commercial
  href: https://artifacts.apis.io/netbox-labs/plans/netbox-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netbox-labs-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/netbox-labs/capabilities/netbox-labs-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/netbox-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/netbox-labs/overlays/netbox-labs-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netbox-labs-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://netboxlabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://netboxlabs.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://netboxlabs.com/docs/netbox/integrations/rest-api/
- group: docs
  title: ''
  type: APIReference
  url: https://netboxlabs.com/docs/netbox/integrations/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://netboxlabs.com/docs/netbox/integrations/rest-api/
- group: company
  title: ''
  type: Blog
  url: https://netboxlabs.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://netboxlabs.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://signup.netboxlabs.com/
- group: operate
  title: ''
  type: Support
  url: https://netboxlabs.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netboxlabs.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netboxlabs.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netboxlabs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.netboxlabs.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://netboxlabs.com/docs/netbox/release-notes/version-4.6
- group: design
  href: https://artifacts.apis.io/netbox-labs/lifecycle/netbox-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netbox-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/netbox-labs/changelog/netbox-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netbox-labs-changelog.yml
- group: build
  href: https://artifacts.apis.io/netbox-labs/packages/netbox-labs-packages.yml
  title: ''
  type: Packages
  url: packages/netbox-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/netbox-labs/packages/netbox-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/netbox-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/netbox-labs/mcp/netbox-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netbox-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/netbox-labs/llms/netbox-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netbox-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/netbox-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/netbox-labs/security/netbox-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netbox-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/netbox-labs/security/netbox-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netbox-labs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://netboxlabs.com/security/
- group: auth
  href: https://artifacts.apis.io/netbox-labs/security/netbox-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netbox-labs-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://netboxlabs.com/security/
- group: commercial
  href: https://artifacts.apis.io/netbox-labs/terms/netbox-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netbox-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/netbox-labs/privacy/netbox-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netbox-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/netbox-labs/compliance/netbox-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/netbox-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/netbox-labs/eligibility/netbox-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/netbox-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/netbox-labs/data-license/netbox-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netbox-labs-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/netboxlabs/skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/netboxlabs/netbox-mcp-server
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/netboxlabs/netbox-branching
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/netboxlabs/netbox-custom-objects
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/netboxlabs/netbox-best-practices
created: '2026-07-17'
description: NetBox Labs is the commercial company behind NetBox, the open-source network source-of-truth (DCIM and IPAM) used by network and infrastructure teams to model sites, racks, devices, interfaces, IP addresses, prefixes, VLANs, circuits, VPNs, and tenancy. It offers NetBox Cloud and NetBox Enterprise alongside the OSS project. NetBox exposes a comprehensive token-authenticated REST API (OpenAPI 3.0, 1,000+ operations across dcim/ipam/circuits/tenancy/virtualization/vpn/wireless), a read-only GraphQL API, official Python (pynetbox) and Go (go-netbox) client libraries, and an official read-only Model Context Protocol (MCP) server for AI agents. The platform is SOC 2 Type II compliant.
finops:
- has_sources: true
  method: derived
  name: NetBox Labs Finops
  primary_unit: ''
  service_category: ''
  slug: netbox-labs-finops
  template: true
image: https://netboxlabs.com/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: NetBox Labs MCP Server
  slug: netbox-mcp-server
modified: '2026-10-06'
name: NetBox Labs
nav: Providers
network: true
overview: 'NetBox Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Authentication Check API, Circuits API, Core API, and 10 more. Tagged areas include Company, Networking, DCIM, IPAM, and Infrastructure.


  The NetBox Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  NetBox Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 33 more developer resources.'
plans:
- name: NetBox Labs Plans Pricing
  plan_count: 3
  slug: netbox-labs-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: NetBox Labs API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 9
  slug: netbox-labs-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.88
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 51.5
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 61.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netbox-labs/netbox-labs-2026-08-07T184929.png
security:
- kind: authentication
  name: NetBox Labs Authentication
  slug: netbox-labs-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: NetBox Labs Domain Security
  slug: netbox-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NetBox Labs Vulnerability Disclosure
  slug: netbox-labs-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: NetBox Labs Trust Center
  slug: netbox-labs-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Onboard a device with interfaces at a site
  slug: netbox-labs-onboard-device
- name: Provision an IP address from a prefix
  slug: netbox-labs-provision-ip
slug: netbox-labs
tags:
- Company
- Networking
- DCIM
- IPAM
- Infrastructure
- Source of Truth
- Network Automation
- OpenAPI
- MCP
website: https://netboxlabs.com/
---
