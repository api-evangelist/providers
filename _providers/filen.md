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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 1
  name: Filen Agentic Access
  operation_count: 170
  slug: filen-agentic-access
  summary_line: 170 operations · 137 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The Health API from Filen — 1 operation(s) for health.
  name: Filen Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API is up
    question: Is the Filen API responding right now?
  phrasing_ops: 1
  slug: filen-health-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Items API from Filen — 3 operation(s) for items.
  name: Filen Items API
  phrasing_intents:
  - id: getUserBaseFolder
    intent: Get the user's root directory UUID
    question: What is the UUID of my root directory?
  - id: postTrashEmpty
    intent: Empty the trash
    question: How do I permanently delete everything in the trash?
  phrasing_ops: 2
  slug: filen-items-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The Shared API from Filen — 8 operation(s) for shared.
  name: Filen Shared API
  phrasing_intents:
  - id: postSharedIn
    intent: List items shared with me
    question: Which files have been shared with my account?
  - id: postSharedOut
    intent: List items I've shared out
    question: What have I shared with other users?
  phrasing_ops: 2
  slug: filen-shared-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The User API from Filen — 7 operation(s) for user.
  name: Filen User API
  phrasing_intents:
  - id: postUserMasterKeys
    intent: Retrieve or save user master keys
    question: How do I retrieve my user master keys?
  - id: postAuthInfo
    intent: Get user authentication info
    question: How do I get the authentication info for a user?
  - id: postLogin
    intent: Log in and get an API key
    question: How do I log in and get an API key?
  - id: getUserKeyPairInfo
    intent: Get the user's encrypted keypair
    question: Where do I get the user's encrypted keypair?
  - id: postUserKeyPairUpdate
    intent: Update the user's keypair
    question: How do I update the user's public and private keys?
  - id: postUserKeyPairSet
    intent: Set the user's keypair
    question: How do I set the user's public and private keys?
  - id: postUserPublicKey
    intent: Get a user's public key
    question: How do I get a user's public key?
  phrasing_ops: 7
  slug: filen-user-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The Auth API from Filen, for auth.
  name: Filen Auth API
  phrasing_intents:
  - id: postRegister
    intent: Register a new user account
    question: How do I sign up a new user with an email and password?
  - id: postConfirmationSend
    intent: Resend a confirmation email
    question: How do I resend the email confirmation to a user who didn't get it?
  phrasing_ops: 2
  slug: filen-auth-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Chat API from Filen, for chat.
  name: Filen Chat API
  phrasing_intents:
  - id: postChatSend
    intent: Send a chat message
    question: How do I send a message in a conversation?
  - id: postChatMute
    intent: Mute or unmute a conversation
    question: How do I mute a conversation so I stop getting notifications?
  - id: postChatEdit
    intent: Edit a sent chat message
    question: Can I edit a chat message I already sent?
  - id: postChatMessageEmbedDisable
    intent: Disable embed previews for a message
    question: How do I stop embed previews from showing on a message?
  - id: postChatConversationsDelete
    intent: Delete a conversation
    question: How do I delete a conversation?
  - id: postChatConversationsLeave
    intent: Leave a conversation
    question: How do I leave a conversation I no longer need?
  - id: postChatMessages
    intent: Fetch chat messages
    question: How do I fetch the messages in a conversation?
  - id: postChatDelete
    intent: Delete a chat message
    question: How do I delete a message I sent?
  phrasing_ops: 21
  slug: filen-chat-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Contacts API from Filen, for contacts.
  name: Filen Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List my contacts
    question: Who are the people I have contacts with?
  - id: getContactsRequestsIn
    intent: List incoming contact requests
    question: Which people have sent me a contact request?
  - id: getContactsRequestsInCount
    intent: Count incoming contact requests
    question: How many contact requests have I received?
  - id: getContactsRequestsOut
    intent: List outgoing contact requests
    question: Which contact requests have I sent out?
  - id: postContactsRequestsOutDelete
    intent: Delete an outgoing contact request
    question: Can I withdraw a contact request I already sent?
  - id: postContactsRequestsSend
    intent: Send a contact request
    question: How do I invite someone to connect with me?
  - id: postContactsRequestsAccept
    intent: Accept an incoming contact request
    question: Can I accept a contact request that was sent to me?
  - id: postContactsRequestsDeny
    intent: Deny an incoming contact request
    question: Can I decline a contact request without adding the person?
  phrasing_ops: 12
  slug: filen-contacts-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The dir API from Filen, for dir.
  name: Filen Dir API
  phrasing_intents:
  - id: postDirContent
    intent: List the contents of a folder
    question: What files and folders are inside a given directory?
  - id: postDirRestore
    intent: Restore a folder from the trash
    question: How do I bring a folder back from the trash?
  - id: postDirCreate
    intent: Create a folder
    question: How do I create a new folder?
  - id: postDirLinkEdit
    intent: Edit a folder's public link
    question: How do I change the password or expiration of a folder's public link?
  - id: postDirDownload
    intent: Download a folder as a zip
    question: How do I download a folder and its contents as a zip?
  - id: postDirLinkRemove
    intent: Remove a folder's public link
    question: How do I remove the public link from a folder?
  - id: postDirDownloadLink
    intent: Download a public folder link
    question: How do I download a folder from a public link?
  - id: postDirDownloadShared
    intent: Download a shared folder
    question: How do I download a folder that was shared with me?
  phrasing_ops: 24
  slug: filen-dir-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The Directories API from Filen, for directories.
  name: Filen Directories API
  phrasing_intents:
  - id: postDir
    intent: Get information about a directory
    question: How do I look up a directory's info by its UUID?
  phrasing_ops: 1
  slug: filen-directories-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The File API from Filen, for file.
  name: Filen File API
  phrasing_intents:
  - id: postFile
    intent: Create a file
    question: How do I upload a file to Filen?
  - id: postFileLinkStatus
    intent: Check a file's public link status
    question: Is the public link for a file still active?
  - id: postFileVersionRestore
    intent: Restore a file version
    question: How do I restore an older version of a file?
  - id: postFileLinkEdit
    intent: Edit a file's public link
    question: How do I change the expiration or password of a file's public link?
  - id: postFileRestore
    intent: Restore a file from the trash
    question: How do I bring a file back from the trash?
  - id: postFilePresent
    intent: Check if a file exists
    question: Is a file with a given UUID still in my account?
  - id: postFileExists
    intent: Check if a file with a name exists in a folder
    question: Does a file with a given name already exist in a folder?
  - id: postFileMove
    intent: Move a file
    question: How do I move a file to another folder?
  phrasing_ops: 14
  slug: filen-file-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The File Transfers API from Filen, for file transfers.
  name: Filen File Transfers API
  phrasing_intents:
  - id: postUploadDone
    intent: Mark a chunked upload as completed
    question: How do I tell Filen the upload of a large file is finished?
  phrasing_ops: 1
  slug: filen-file-transfers-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The (internal) API from Filen, for (internal).
  name: Filen (internal) API
  phrasing_intents:
  - id: postUserAffiliatePayout
    intent: Request an affiliate payout
    question: How do I request a payout for my affiliate earnings?
  - id: postUserSubCreate
    intent: Create a subscription checkout URL
    question: How do I generate a checkout link for a subscription plan?
  - id: postUserAvatar
    intent: Upload a user avatar
    question: How do I upload a new profile picture?
  phrasing_ops: 3
  slug: filen-internal-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The Item API from Filen, for item.
  name: Filen Item API
  phrasing_intents:
  - id: postItemFavorite
    intent: Mark an item as a favorite
    question: How do I favorite a file or folder?
  - id: postItemShare
    intent: Share an item with a user
    question: How do I share a file with a colleague?
  - id: postItemSharedRename
    intent: Rename a shared item
    question: How do I rename an item that was shared with me?
  - id: postItemLinkedRename
    intent: Rename a public link item
    question: How do I rename a file in a public link?
  - id: postItemLinked
    intent: Check whether an item is in a public link
    question: Is a particular item part of a public link?
  - id: postItemShared
    intent: Check whether an item is shared
    question: Is an item currently shared with me?
  - id: postItemSharedInRemove
    intent: Remove an item shared with me
    question: How do I remove an item that was shared with my account?
  - id: postItemSharedOutRemove
    intent: Remove an item I shared with someone
    question: How do I stop sharing an item I sent to another user?
  phrasing_ops: 8
  slug: filen-item-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Misc API from Filen, for misc.
  name: Filen Misc API
  phrasing_intents:
  - id: getVersions
    intent: Get the current client versions
    question: Which client versions are available for download?
  phrasing_ops: 1
  slug: filen-misc-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  description: The Mobile API from Filen, for mobile.
  name: Filen Mobile API
  phrasing_intents:
  - id: postMobileOfflineFiles
    intent: Get info about files for offline sync
    question: How do I get the files my mobile app should sync offline?
  phrasing_ops: 1
  slug: filen-mobile-api
- baseURL: https://gateway.filen.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Notes API from Filen, for notes.
  name: Filen Notes API
  phrasing_intents:
  - id: getNotes
    intent: List my notes
    question: What notes do I have in Filen?
  - id: postNotesContent
    intent: Get the content of a note
    question: How do I read the content of a note by its UUID?
  - id: postNotesHistory
    intent: Get a note's edit history
    question: Who edited a note and when?
  - id: postNotesHistoryRestore
    intent: Restore a note from its history
    question: Can I undo a change to a note by restoring an earlier version?
  - id: postNotesCreate
    intent: Create a note
    question: How do I create a new note with a title?
  - id: postNotesDelete
    intent: Delete a note
    question: How do I permanently delete a note?
  - id: postNotesTrash
    intent: Trash a note
    question: How do I move a note to the trash?
  - id: postNotesArchive
    intent: Archive a note
    question: How do I archive a note?
  phrasing_ops: 24
  slug: filen-notes-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/filen/capabilities/filen-capability-edges.yml
  title: Filen Business Capability Map
  type: CapabilityMap
  url: capabilities/filen-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/filen/agentic-access/filen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filen-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/filen/plans/filen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filen-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filen/rules/filen-rules.yml
  title: ''
  type: Spectral
  url: rules/filen-rules.yml
- group: design
  href: https://artifacts.apis.io/filen/json-ld/filen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filen-context.jsonld
- group: design
  href: https://artifacts.apis.io/filen/vocabulary/filen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filen-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/filen/data-model/filen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filen-data-model.yml
- group: build
  href: https://artifacts.apis.io/filen/cli/filen-cli.yml
  title: ''
  type: CLI
  url: cli/filen-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://filen.io/security
- group: auth
  href: https://artifacts.apis.io/filen/authentication/filen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filen-authentication.yml
- group: design
  href: https://artifacts.apis.io/filen/conformance/filen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filen-conformance.yml
- group: other
  href: https://artifacts.apis.io/filen/hosts/filen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filen-hosts.yml
- group: other
  href: https://artifacts.apis.io/filen/vendors/filen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filen-vendors.yml
- group: build
  href: https://artifacts.apis.io/filen/packages/filen-packages.yml
  title: ''
  type: SDKs
  url: packages/filen-packages.yml
- group: build
  href: https://artifacts.apis.io/filen/packages/filen-packages.yml
  title: ''
  type: Packages
  url: packages/filen-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://filen.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FilenCloudDienste
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.filen.io/docs/desktop/setup
- group: auth
  href: https://artifacts.apis.io/filen/security/filen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/filen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/filen/security/filen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filen/security/filen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filen.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.filen.io
- group: commercial
  title: ''
  type: Pricing
  url: https://filen.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filen.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filen.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://filen.io/hub
- group: commercial
  href: https://artifacts.apis.io/filen/terms/filen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/filen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/filen/privacy/filen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/filen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/filen/eligibility/filen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/filen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/filen/ai-preferences/filen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/filen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/filen/data-license/filen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/filen-data-license.yml
created: '2026-10-28'
description: Filen provides next‑generation end‑to‑end encrypted cloud storage, offering zero‑knowledge security for individuals and teams. Its platform includes web, desktop, mobile, and CLI clients, a network drive feature, and a focus on privacy, transparency, and open‑source tools. Users can store, sync, and share files securely without the provider ever accessing the data.
finops:
- has_sources: true
  method: derived
  name: Filen Finops
  primary_unit: subscription
  service_category: ''
  slug: filen-finops
  template: false
image: https://filen.io/og.png
json_schemas:
- name: response
  property_count: 3
  slug: filen-response
jsonld:
- class_count: 1
  name: Filen Context
  property_count: 3
  slug: filen-context
layout: provider
modified: '2026-10-28'
name: Filen
nav: Providers
network: true
overview: 'Filen publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Health API, Items API, Shared API, and 13 more. Tagged areas include Company, Cloud Storage, Encryption, Zero Knowledge, and File Sync.


  The Filen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Filen''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, support, and 26 more developer resources.'
plans:
- name: Filen Plans Pricing
  plan_count: 4
  slug: filen-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Filen Rate Limits
  slug: filen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Filen API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 3
  slug: filen-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.34
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/filen/filen-2026-11-03T132000.png
security:
- kind: authentication
  name: Filen Authentication
  slug: filen-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Filen Domain Security
  slug: filen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Filen Vulnerability Disclosure
  slug: filen-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Filen Trust Center
  slug: filen-trust-center
  summary_line: ISO 27001, GDPR
slug: filen
tags:
- Company
- Cloud Storage
- Encryption
- Zero Knowledge
- File Sync
website: https://filen.io/
---
