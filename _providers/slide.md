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
    agentic_access: false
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
    operation_distinctiveness: distinct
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
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [accounts](#model/account)
  name: Slide Accounts API
  phrasing_intents:
  - id: Accounts
    intent: List accounts
    question: Which accounts exist in my Slide organization?
  - id: AccountByID
    intent: Get an account
    question: What are the details of one account?
  - id: AccountUpdate
    intent: Update an account's alert emails
    question: How do I change the alert emails for an account?
  phrasing_ops: 3
  slug: slide-accounts-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [agents](#model/agent)
  name: Slide Agents API
  phrasing_intents:
  - id: Agents
    intent: List backup agents
    question: Which backup agents are paired to a device?
  - id: AgentPrePair
    intent: Create an agent for auto-pairing
    question: How do I create an agent for an auto-pair installation?
  - id: AgentPair
    intent: Pair an agent with a device
    question: How do I pair an agent to a device using its pairing code?
  - id: AgentByID
    intent: Get a backup agent
    question: What are the settings of one backup agent?
  - id: AgentUpdate
    intent: Update a backup agent
    question: How do I change an agent's backup schedule?
  - id: FileSearch
    intent: Search files on an agent
    question: How do I find files on a backup agent?
  - id: PathVersion
    intent: List file versions on an agent
    question: How do I see the different versions of a file on an agent?
  - id: AgentPassphraseAdd
    intent: Add a passphrase to an agent
    question: How do I add a passphrase to an agent?
  phrasing_ops: 13
  slug: slide-agents-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [alerts](#model/alert)
  name: Slide Alerts API
  phrasing_intents:
  - id: Alerts
    intent: List device and agent alerts
    question: Which devices or agents have active alerts?
  - id: AlertByID
    intent: Get an alert
    question: What is the status of a specific alert?
  - id: AlertUpdate
    intent: Resolve an alert
    question: How do I mark an alert as resolved?
  phrasing_ops: 3
  slug: slide-alerts-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: The Audits API from Slide — 4 operation(s) for audits.
  name: Slide Audits API
  phrasing_intents:
  - id: Audits
    intent: List audit logs
    question: Who changed what in my account last week?
  - id: AuditActions
    intent: List audit actions
    question: What kinds of actions are being audited?
  - id: AuditResources
    intent: List audit resource types
    question: Which resource types can I audit?
  - id: AuditByID
    intent: Get an audit log
    question: How do I read one audit log entry?
  phrasing_ops: 4
  slug: slide-audits-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [backups](#model/backup)
  name: Slide Backups API
  phrasing_intents:
  - id: Backups
    intent: List backups
    question: Which backups have been run on a particular device?
  - id: BackupStart
    intent: Start a backup for an agent
    question: Can I start a backup for a specific agent?
  - id: BackupByID
    intent: Get a backup
    question: What is the status of one backup?
  phrasing_ops: 3
  slug: slide-backups-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [clients](#model/client)
  name: Slide Clients API
  phrasing_intents:
  - id: Clients
    intent: List clients
    question: Which clients have I created?
  - id: ClientCreate
    intent: Create a client
    question: How do I add a new client to Slide?
  - id: ClientDelete
    intent: Delete a client
    question: How do I remove a client?
  - id: ClientByID
    intent: Get a client
    question: What are the details of one client?
  - id: ClientUpdate
    intent: Update a client
    question: Can I rename an existing client?
  phrasing_ops: 5
  slug: slide-clients-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [devices](#model/device)
  name: Slide Devices API
  phrasing_intents:
  - id: Devices
    intent: List devices
    question: Which devices are registered in my Slide account?
  - id: DeviceByID
    intent: Get a device
    question: What is the current state of one device?
  - id: DeviceUpdate
    intent: Rename or reassign a device
    question: How do I rename a device's display name?
  - id: DeviceNetworkGet
    intent: Get a device's network configuration
    question: What IP and DNS settings does a device currently use?
  - id: DeviceNetworkUpdate
    intent: Change a device's network settings
    question: How do I set a static IP on a device?
  - id: DevicePowerOff
    intent: Power off a device
    question: How do I turn a device off remotely?
  - id: DeviceReboot
    intent: Reboot a device
    question: How do I reboot a device remotely?
  - id: DeviceVLANList
    intent: List a device's VLANs
    question: Which VLANs are configured on a device?
  phrasing_ops: 12
  slug: slide-devices-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [networks](#model/network)
  name: Slide Networks API
  phrasing_intents:
  - id: Networks
    intent: List disaster networks
    question: Which disaster networks exist in my Slide account?
  - id: NetworkCreate
    intent: Create a disaster network
    question: How do I create a disaster network with DHCP and a VLAN tag?
  - id: NetworkDelete
    intent: Delete a disaster network
    question: How do I delete a disaster network?
  - id: NetworkByID
    intent: Get a disaster network
    question: What are the settings of one disaster network?
  - id: NetworkUpdate
    intent: Update a disaster network
    question: How do I rename a disaster network?
  - id: NetworkIPSecConnCreate
    intent: Create an IPsec connection on a network
    question: How do I connect a disaster network to a partner's networks over IPsec?
  - id: NetworkIPSecConnDelete
    intent: Delete an IPsec connection from a network
    question: How do I remove an IPsec connection from a disaster network?
  - id: NetworkIPSecConnUpdate
    intent: Update an IPsec connection on a network
    question: How do I rename an IPsec connection on a disaster network?
  phrasing_ops: 14
  slug: slide-networks-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [file restores](#model/filerestore)
  name: Slide Restores (File) API
  phrasing_intents:
  - id: FileRestores
    intent: List file restores
    question: Which file restores have been requested?
  - id: FileRestoreCreate
    intent: Request a file restore
    question: How do I restore a file from a snapshot?
  - id: FileRestoreDelete
    intent: Delete a file restore
    question: Can I cancel a file restore request?
  - id: FileRestoreByID
    intent: Get a file restore
    question: What is the status of a file restore?
  - id: FileRestoreBrowse
    intent: Browse files in a restore
    question: Can I browse the files inside a restore?
  phrasing_ops: 5
  slug: slide-restores-file-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [image exports](#model/imageexport)
  name: Slide Restores (Image) API
  phrasing_intents:
  - id: Images
    intent: List image exports
    question: Which image exports are available for restoring a device?
  - id: ImageCreate
    intent: Create an image export
    question: How do I create an image export from a snapshot for a device?
  - id: ImageDelete
    intent: Delete an image export
    question: How do I delete an image export I no longer need?
  - id: ImageByID
    intent: Get an image export
    question: What type and status does a given image export have?
  - id: ImageUpdate
    intent: Update an image export
    question: Can I change which clients an image export is shared with?
  - id: ImageBrowse
    intent: Browse the files in an image export
    question: Can I list the files inside an image export?
  phrasing_ops: 6
  slug: slide-restores-image-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [push file restores](#model/filerestorepush)
  name: Slide Restores (Push) API
  phrasing_intents:
  - id: FileRestorePushes
    intent: List pushes for a file restore
    question: Which pushes have been attempted to restore a file?
  - id: FileRestorePushCreate
    intent: Push a file to the protected system
    question: How do I push a file back to the protected system?
  - id: FileRestorePushStatus
    intent: Get a file restore push's status
    question: Has a particular file restore push finished?
  - id: FileRestorePushUpdate
    intent: Cancel a file restore push
    question: Can I cancel a file restore push that is still in progress?
  phrasing_ops: 4
  slug: slide-restores-push-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [virtual machines](#model/virtualmachine)
  name: Slide Restores (Virtual Machine) API
  phrasing_intents:
  - id: Virts
    intent: List virtual machines restored from snapshots
    question: Which VMs have been restored from snapshots?
  - id: VirtCreate
    intent: Restore a snapshot to a virtual machine
    question: How do I restore a snapshot to a new VM?
  - id: VirtDelete
    intent: Delete a restored virtual machine
    question: How do I delete a VM I restored?
  - id: VirtByID
    intent: Get a restored virtual machine
    question: What are the details of one restored VM?
  - id: VirtUpdate
    intent: Update a restored virtual machine
    question: Can I change the memory or CPU count of a restored VM?
  phrasing_ops: 5
  slug: slide-restores-virtual-machine-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [snapshots](#model/snapshot)
  name: Slide Snapshots API
  phrasing_intents:
  - id: Snapshots
    intent: List backup snapshots
    question: Which snapshots exist for an agent?
  - id: SnapshotByID
    intent: Get a backup snapshot
    question: What are the details of one snapshot?
  - id: SnapshotServiceVerification
    intent: Check a snapshot's service verification
    question: Did the service verify this snapshot?
  phrasing_ops: 3
  slug: slide-snapshots-api
- baseURL: https://api.slide.tech
  baseurl_source: declared
  description: Everything about [users](#model/user)
  name: Slide Users API
  phrasing_intents:
  - id: Users
    intent: List users
    question: Who are the users in my Slide account?
  - id: UserByID
    intent: Get a user
    question: How do I look up one user by ID?
  - id: UserAvatarByID
    intent: Get a user's avatar
    question: How do I download a user's profile picture?
  phrasing_ops: 3
  slug: slide-users-api
artifact_total: 35
collections:
- collection_type: open
  name: Slide Accounts API
  slug: open-slide-accounts-api
- collection_type: open
  name: Slide Accounts Agents API
  slug: open-slide-agents-api
- collection_type: open
  name: Slide Accounts Alerts API
  slug: open-slide-alerts-api
- collection_type: open
  name: Slide Accounts Audits API
  slug: open-slide-audits-api
- collection_type: open
  name: Slide Accounts Backups API
  slug: open-slide-backups-api
- collection_type: open
  name: Slide Accounts Clients API
  slug: open-slide-clients-api
- collection_type: open
  name: Slide Accounts Devices API
  slug: open-slide-devices-api
- collection_type: open
  name: Slide Accounts Networks API
  slug: open-slide-networks-api
- collection_type: open
  name: Slide Accounts Restores (File) API
  slug: open-slide-restores-file-api
- collection_type: open
  name: Slide Accounts Restores (Image) API
  slug: open-slide-restores-image-api
- collection_type: open
  name: Slide Accounts Restores (Push) API
  slug: open-slide-restores-push-api
- collection_type: open
  name: Slide Accounts Restores (Virtual Machine) API
  slug: open-slide-restores-virtual-machine-api
- collection_type: open
  name: Slide Accounts Snapshots API
  slug: open-slide-snapshots-api
- collection_type: open
  name: Slide Accounts Users API
  slug: open-slide-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://slide.tech/news
- group: other
  href: https://artifacts.apis.io/slide/capabilities/slide-capability-edges.yml
  title: Slide Business Capability Map
  type: CapabilityMap
  url: capabilities/slide-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/slide/security/slide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slide-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/slide/authentication/slide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slide-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://slide.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.slide.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.slide.tech
- group: docs
  title: ''
  type: APIReference
  url: https://docs.slide.tech/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.slide.tech/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/Ggb3xv3kWG
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slide.tech
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.slide.tech/releases/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.slide.tech/deprecations/
- group: start
  title: ''
  type: Login
  url: https://console.slide.tech/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slide.tech/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slide.tech/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://docs.slide.tech/security-and-trust/
- group: design
  href: https://artifacts.apis.io/slide/errors/slide-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/slide-error-codes.yml
- group: design
  href: https://artifacts.apis.io/slide/conventions/slide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slide-conventions.yml
- group: design
  href: https://artifacts.apis.io/slide/data-model/slide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slide-data-model.yml
- group: design
  href: https://artifacts.apis.io/slide/lifecycle/slide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slide-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/slide/changelog/slide-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slide-changelog.yml
- group: agent
  href: https://artifacts.apis.io/slide/mcp/slide-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/slide-mcp.yml
- group: other
  href: https://artifacts.apis.io/slide/overlays/slide-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slide-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/slide/conformance/slide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slide-conformance.yml
- group: auth
  href: https://artifacts.apis.io/slide/security/slide-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/slide-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/slide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/slide/llms/slide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slide-llms.txt
- group: commercial
  href: https://artifacts.apis.io/slide/terms/slide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/slide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/slide/privacy/slide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/slide-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/slide/deprecation/slide-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/slide-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/slide/compliance/slide-compliance.yml
  title: ''
  type: Attestations
  url: compliance/slide-compliance.yml
- group: other
  href: https://artifacts.apis.io/slide/eligibility/slide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/slide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/slide/data-license/slide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/slide-data-license.yml
created: '2026-07-17'
description: Slide is a modern, security-first Business Continuity and Disaster Recovery (BCDR) platform built exclusively for Managed Service Providers (MSPs). Founded by Datto creator Austin McChord, Slide pairs on-premise Slide Box appliances with the Slide Cloud to deliver always-encrypted, block-level backup, snapshot management, file and image restores, and virtualization. Its open REST API (api.slide.tech) gives MSPs full programmatic control to integrate, extend, and automate agents, devices, backups, snapshots, restores, networks, clients, users, alerts, and audit logs within their existing tooling. The platform uses AES-256 and ZFS native encryption, offers month-to-month subscriptions, and is SOC 2 Type 1 certified.
image: https://images.prismic.io/slide/aiG5lQeQX7-eWv32_image-3-.png
layout: provider
modified: '2026-10-06'
name: Slide
nav: Providers
network: true
overview: 'Slide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Agents API, Alerts API, and 11 more. Tagged areas include Company, Backup, Disaster Recovery, Business Continuity, and BCDR.


  The Slide catalog on APIs.io includes 1 Spectral governance ruleset.


  Slide''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, changelog, and 27 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Slide API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 11
  slug: slide-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.61
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 72.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 56.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/slide/slide-2026-08-17T081918.png
security:
- kind: authentication
  name: Slide Authentication
  slug: slide-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Slide Domain Security
  slug: slide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Slide Trust Center
  slug: slide-trust-center
  summary_line: SOC 2 Type 1 (Security and Availability Trust Services Criteria)
skill_count: 3
skills:
- name: Restore files from a Slide snapshot
  slug: slide-file-restore
  url: https://artifacts.apis.io/slide/skills/slide-file-restore.md
- name: Pair a Slide protection agent and start a backup
  slug: slide-pair-agent-and-backup
  url: https://artifacts.apis.io/slide/skills/slide-pair-agent-and-backup.md
- name: Virtualize a Slide snapshot for disaster recovery
  slug: slide-virtualize-snapshot
  url: https://artifacts.apis.io/slide/skills/slide-virtualize-snapshot.md
slug: slide
tags:
- Company
- Backup
- Disaster Recovery
- Business Continuity
- BCDR
- Managed Service Providers
- MSP
- Data Protection
- Cloud Storage
- Virtualization
website: https://slide.tech
---
