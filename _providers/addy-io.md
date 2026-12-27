---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 10
  name: addy.io Agentic Access
  operation_count: 104
  slug: addy-io-agentic-access
  summary_line: 104 operations · 82 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Account Details API from addy.io — 1 operation(s) for account details.
  name: addy.io Account Details API
  phrasing_intents:
  - id: getAllAccountDetails
    intent: Get all account details
    question: What account details are stored for my account?
  phrasing_ops: 1
  slug: addy-io-account-details-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Account Notifications API from addy.io — 1 operation(s) for account notifications.
  name: addy.io Account Notifications API
  phrasing_intents:
  - id: getAllAccountNotifications
    intent: List account notifications
    question: What notifications have been sent to my account?
  phrasing_ops: 1
  slug: addy-io-account-notifications-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Alias Bulk Actions API from addy.io — 10 operation(s) for alias bulk actions.
  name: addy.io Alias Bulk Actions API
  phrasing_intents:
  - id: bulkGetSpecificAliases
    intent: Get several aliases by ID
    question: How do I fetch a batch of aliases when I already know their IDs?
  - id: bulkActivateSpecificAliases
    intent: Activate several aliases
    question: How do I turn on a batch of aliases at once?
  - id: bulkDeactivateSpecificAliases
    intent: Deactivate several aliases
    question: How do I pause a batch of aliases without deleting them?
  - id: bulkPinSpecificAliases
    intent: Pin several aliases to the top
    question: How do I make a batch of aliases show at the top of my list?
  - id: bulkUnpinSpecificAliases
    intent: Unpin several aliases
    question: How do I stop pinning a batch of aliases?
  - id: bulkDeleteSpecificAliases
    intent: Delete several aliases
    question: How do I permanently delete a batch of aliases?
  - id: bulkRestoreSpecificAliases
    intent: Restore several deleted aliases
    question: How do I bring back aliases I deleted earlier?
  - id: bulkForgetSpecificAliases
    intent: Forget several aliases
    question: How do I forget aliases so they're no longer tracked?
  phrasing_ops: 10
  slug: addy-io-alias-bulk-actions-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Aliases API from addy.io — 12 operation(s) for aliases.
  name: addy.io Aliases API
  phrasing_intents:
  - id: getAllAliases
    intent: List email aliases
    question: Which aliases do I have set up?
  - id: createNewAlias
    intent: Create an email alias
    question: How do I create a new disposable email alias?
  - id: getASpecificAlias
    intent: Get an email alias
    question: What are the details of one specific alias?
  - id: updateASpecificAlias
    intent: Update an email alias
    question: Can I change the description or from name of an existing alias?
  - id: deleteASpecificAlias
    intent: Delete an email alias
    question: How do I delete an alias I no longer use?
  - id: restoreASpecificDeletedAlias
    intent: Restore a deleted alias
    question: Can I bring back an alias I deleted by mistake?
  - id: forgetASpecificAlias
    intent: Forget an alias
    question: How do I permanently forget an alias I no longer need?
  - id: activateASpecificAlias
    intent: Activate an alias
    question: How do I turn an inactive alias back on?
  phrasing_ops: 15
  slug: addy-io-aliases-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The API Token API from addy.io — 1 operation(s) for api token.
  name: addy.io API Token API
  phrasing_intents:
  - id: getDetailsAboutTheCurrentAPIToken
    intent: Get details about the current API token
    question: Which API token is my current request authenticated with?
  phrasing_ops: 1
  slug: addy-io-api-token-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The App Version API from addy.io — 1 operation(s) for app version.
  name: addy.io App Version API
  phrasing_intents:
  - id: getTheCurrentAddyioAppVersion
    intent: Get the current addy.io app version
    question: Which version of the addy.io app is running on my self-hosted instance?
  phrasing_ops: 1
  slug: addy-io-app-version-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Blocklist API from addy.io — 4 operation(s) for blocklist.
  name: addy.io Blocklist API
  phrasing_intents:
  - id: getAllBlocklistEntries
    intent: List blocked emails and domains
    question: Which email addresses and domains are on the blocklist?
  - id: createNewBlocklistEntry
    intent: Block an email or domain
    question: How do I block a spam email address from being sent to?
  - id: bulkCreateBlocklistEntries
    intent: Block many emails or domains at once
    question: Can I block a batch of email addresses in one request?
  - id: bulkDeleteBlocklistEntries
    intent: Remove many blocklist entries
    question: How do I unblock a batch of addresses I added by mistake?
  - id: deleteASpecificBlocklistEntry
    intent: Unblock one email or domain
    question: How do I remove a single email address from the blocklist?
  phrasing_ops: 5
  slug: addy-io-blocklist-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Domain Options API from addy.io — 1 operation(s) for domain options.
  name: addy.io Domain Options API
  phrasing_intents:
  - id: getDomainOptions
    intent: List domains available for aliases
    question: Which domains can I pick from when creating an alias?
  phrasing_ops: 1
  slug: addy-io-domain-options-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Domains API from addy.io — 12 operation(s) for domains.
  name: addy.io Domains API
  phrasing_intents:
  - id: getAllDomains
    intent: List all custom domains
    question: Which custom domains do I have set up?
  - id: createNewDomain
    intent: Create a custom domain
    question: How do I add a new custom domain?
  - id: getASpecificDomain
    intent: Get a custom domain
    question: What are the settings of one domain?
  - id: updateASpecificDomain
    intent: Update a custom domain
    question: Can I change the from name on a domain?
  - id: deleteASpecificDomain
    intent: Delete a custom domain
    question: How do I remove a custom domain?
  - id: updateDefaultRecipientForASpecificDomain
    intent: Set a domain's default recipient
    question: How do I make one recipient the default for a domain?
  - id: checkDomainSendingRecords
    intent: Check a domain's DNS sending records
    question: Are my DNS records set up correctly for sending?
  - id: activateASpecificDomain
    intent: Activate a custom domain
    question: How do I activate a custom domain?
  phrasing_ops: 15
  slug: addy-io-domains-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Endpoints API from addy.io — 1 operation(s) for endpoints.
  name: addy.io Endpoints API
  phrasing_intents:
  - id: checkIfTheGivenFromAddressorDomainIsBlockedForTheRecipientsUser
    intent: Check if a sender is blocked for a recipient
    question: Is a sender's address or domain on a recipient's blocklist in addy.io?
  phrasing_ops: 1
  slug: addy-io-endpoints-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Failed Deliveries API from addy.io — 5 operation(s) for failed deliveries.
  name: addy.io Failed Deliveries API
  phrasing_intents:
  - id: getAllFailedDeliveries
    intent: List failed deliveries
    question: Which emails failed to deliver to my inbox?
  - id: getASpecificFailedDelivery
    intent: Get one failed delivery
    question: What happened when a specific email failed to deliver?
  - id: deleteASpecificFailedDelivery
    intent: Delete one failed delivery
    question: How do I remove a single failed delivery from the list?
  - id: bulkDeleteFailedDeliveries
    intent: Delete several failed deliveries
    question: Can I clear out a batch of failed deliveries at once?
  - id: downloadASpecificFailedDelivery
    intent: Download a failed delivery
    question: Can I download the original message of a failed delivery?
  - id: resendASpecificFailedDelivery
    intent: Resend a failed delivery
    question: How do I resend an email that bounced?
  phrasing_ops: 6
  slug: addy-io-failed-deliveries-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Labels API from addy.io — 2 operation(s) for labels.
  name: addy.io Labels API
  phrasing_intents:
  - id: getAllLabels
    intent: List labels
    question: What labels have I created?
  - id: createNewLabel
    intent: Create a label
    question: How do I create a new label?
  - id: getASpecificLabel
    intent: Get a label
    question: What name and colour does a specific label have?
  - id: updateASpecificLabel
    intent: Update a label
    question: Can I change a label's name or colour?
  - id: deleteASpecificLabel
    intent: Delete a label
    question: How do I delete a label?
  phrasing_ops: 5
  slug: addy-io-labels-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Recipients API from addy.io — 18 operation(s) for recipients.
  name: addy.io Recipients API
  phrasing_intents:
  - id: getAllRecipients
    intent: List encrypted recipients
    question: Which encrypted recipients do I have set up?
  - id: createNewRecipient
    intent: Add an encrypted recipient
    question: How do I add a new encrypted recipient?
  - id: getASpecificRecipient
    intent: Get an encrypted recipient
    question: What are the details of one encrypted recipient?
  - id: updateASpecificRecipient
    intent: Update an encrypted recipient
    question: Can I change the description of an encrypted recipient?
  - id: deleteASpecificRecipient
    intent: Delete an encrypted recipient
    question: How do I delete an encrypted recipient?
  - id: resendTheVerificationEmailForARecipient
    intent: Resend an encrypted recipient's verification email
    question: How do I resend the verification email for an encrypted recipient?
  - id: addPublicKeyForASpecificRecipient
    intent: Add a public key to an encrypted recipient
    question: How do I add a public key to an encrypted recipient?
  - id: removePublicKeyForASpecificRecipient
    intent: Remove an encrypted recipient's public key
    question: How do I remove a public key from an encrypted recipient?
  phrasing_ops: 22
  slug: addy-io-recipients-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Rules API from addy.io — 5 operation(s) for rules.
  name: addy.io Rules API
  phrasing_intents:
  - id: getAllRules
    intent: List all mail rules
    question: What mail rules are set up for my aliases?
  - id: createNewRule
    intent: Create a mail rule
    question: How do I filter incoming mail into a folder with a rule?
  - id: getASpecificRule
    intent: Get one mail rule
    question: What conditions and actions does a specific rule have?
  - id: updateASpecificRule
    intent: Update a mail rule
    question: Can I change the conditions of an existing rule?
  - id: deleteASpecificRule
    intent: Delete a mail rule
    question: How do I permanently remove a rule?
  - id: updateTheOrderOfTheRules
    intent: Reorder mail rules
    question: Can I change the order in which my mail rules are evaluated?
  - id: activateASpecificRule
    intent: Activate a mail rule
    question: How do I turn on a rule I've created but not activated?
  - id: deactivateASpecificRule
    intent: Deactivate a mail rule
    question: How do I temporarily switch off a rule without deleting it?
  phrasing_ops: 8
  slug: addy-io-rules-api
- baseURL: https://app.addy.io
  baseurl_source: declared
  description: The Usernames API from addy.io — 9 operation(s) for usernames.
  name: addy.io Usernames API
  phrasing_intents:
  - id: getAllUsernames
    intent: List all usernames
    question: Which usernames have I created?
  - id: createNewUsername
    intent: Create a username
    question: How do I create a new username?
  - id: getASpecificUsername
    intent: Get a username
    question: What is the default recipient of a username?
  - id: updateASpecificUsername
    intent: Update a username
    question: Can I change the description of a username?
  - id: deleteASpecificUsername
    intent: Delete a username
    question: How do I delete a username I no longer need?
  - id: updateDefaultRecipientForASpecificUsername
    intent: Set a username's default recipient
    question: How do I change where mail sent to a username lands?
  - id: activateASpecificUsername
    intent: Activate a username
    question: How do I activate a username so it starts receiving mail?
  - id: deactivateASpecificUsername
    intent: Deactivate a username
    question: How do I stop a username from receiving mail?
  phrasing_ops: 12
  slug: addy-io-usernames-api
artifact_total: 24
asyncapis:
- description: ''
  name: Addy Io Webhooks
  slug: addy-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/addy-io/capabilities/addy-io-capability-edges.yml
  title: addy.io Business Capability Map
  type: CapabilityMap
  url: capabilities/addy-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/addy-io/agentic-access/addy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/addy-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/addy-io/rules/addy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/addy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/addy-io/vocabulary/addy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/addy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/addy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/addy-io/conformance/addy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/addy-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/addy-io/overlays/addy-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/addy-io-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/addy-io/well-known/addy-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addy-io-security.txt
- group: agent
  href: https://artifacts.apis.io/addy-io/well-known/addy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/addy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/addy-io/hosts/addy-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/addy-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://addy.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://addy.io/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.addy.io/
- group: auth
  title: ''
  type: Security
  url: https://addy.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://addy.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://addy.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.addy.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anonaddy
- group: operate
  title: ''
  type: ChangeLog
  url: https://addy.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://addy.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://addy.io/help/category/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://app.addy.io/docs/
- group: auth
  href: https://artifacts.apis.io/addy-io/security/addy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/addy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://app.addy.io/
- group: commercial
  href: https://artifacts.apis.io/addy-io/terms/addy-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/addy-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/addy-io/privacy/addy-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/addy-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/addy-io/eligibility/addy-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/addy-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/addy-io/ai-preferences/addy-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/addy-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/addy-io/data-license/addy-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/addy-io-data-license.yml
created: '2026-10-28'
description: Addy.io provides a web application that enables users to register, log in, and manage their personal account information. The platform includes a dashboard for account settings and integrates with payment services such as Stripe, offering a SaaS solution for address and email related workflows.
finops:
- has_sources: true
  method: derived
  name: addy.io Finops
  primary_unit: subscription
  service_category: ''
  slug: addy-io-finops
  template: false
image: https://app.addy.io/og-image.png
layout: provider
modified: '2026-10-28'
name: addy.io
nav: Providers
network: true
overview: 'addy.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account Details API, Account Notifications API, Alias Bulk Actions API, and 12 more. Tagged areas include Company, Email, Address, Software-as-a-Service, and Web App.


  The addy.io catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  addy.io''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: addy.io Plans Pricing
  plan_count: 8
  slug: addy-io-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: addy.io API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: addy-io-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.42
  coverage:
    artifact_dirs: 41
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 56.2
    developer_ergonomics: 31.9
    discoverability: 76.8
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/addy-io/addy-io-2026-11-03T120259.png
security:
- kind: authentication
  name: addy.io Authentication
  slug: addy-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: addy.io Domain Security
  slug: addy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: addy.io Vulnerability Disclosure
  slug: addy-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-account-details
  slug: addy-io-get-account-details
  url: https://artifacts.apis.io/addy-io/skills/addy-io-get-account-details.md
slug: addy-io
tags:
- Company
- Email
- Address
- Software-as-a-Service
- Web App
website: https://app.addy.io/
---
