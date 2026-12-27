---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 2
  name: Google Gmail Agentic Access
  operation_count: 93
  slug: google-gmail-agentic-access
  summary_line: 93 operations · 56 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: Remote Model Context Protocol server for Gmail (Developer Preview) exposing 23 tools to search threads, read messages, create drafts, and label, trash or spam-mark mail, authorized with OAuth 2.0 agen
  name: Gmail MCP Server
  slug: google-gmail-mcp-server
- baseURL: https://gmailpostmastertools.googleapis.com
  baseurl_source: declared
  description: The Domains API from Google Gmail — 8 operation(s) for domains.
  name: Google Gmail Domains API
  phrasing_intents:
  - id: gmailpostmastertools.domains.create
    intent: Register a domain in Postmaster Tools
    question: How do I add a new domain to Postmaster Tools?
  - id: gmailpostmastertools.domains.list
    intent: List domains registered in Postmaster Tools
    question: Which domains have I registered in Gmail Postmaster Tools?
  - id: gmailpostmastertools.domains.delete
    intent: Remove a domain from Postmaster Tools
    question: How do I delete a domain from my account?
  - id: gmailpostmastertools.domains.get
    intent: Get a registered domain's details
    question: What metadata is stored for one of my domains?
  - id: gmailpostmastertools.domains.verify
    intent: Verify ownership of a domain
    question: How do I prove I own a domain at the DNS level?
  - id: gmailpostmastertools.domains.getComplianceStatus
    intent: Check a domain's compliance status
    question: Is my domain compliant with Gmail's sending policies?
  - id: gmailpostmastertools.domains.getVerificationToken
    intent: Get a domain verification token
    question: Where do I get the DNS token to verify a domain?
  - id: gmailpostmastertools.domains.users.patch
    intent: Change a user's permission on a domain
    question: How do I change a user's permission on a domain?
  phrasing_ops: 13
  slug: google-gmail-domains-api
- baseURL: https://gmailpostmastertools.googleapis.com
  baseurl_source: declared
  description: The DomainStats API from Google Gmail — 1 operation(s) for domainstats.
  name: Google Gmail Domain Stats API
  phrasing_intents:
  - id: gmailpostmastertools.domainStats.batchQuery
    intent: Query domain stats for several domains
    question: Can I pull domain reputation stats for many domains in one request?
  phrasing_ops: 1
  slug: google-gmail-domainstats-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: The Users API from Google Gmail — 48 operation(s) for users.
  name: Google Gmail Users API
  phrasing_intents:
  - id: gmail.users.stop
    intent: Stop push notifications for a mailbox
    question: How do I turn off push notifications for a user's mailbox?
  - id: gmail.users.watch
    intent: Set up push notifications for a mailbox
    question: How do I get push notifications when a user's mailbox changes?
  - id: gmail.users.getProfile
    intent: Get a user's Gmail profile
    question: What is the current user's Gmail profile?
  - id: gmail.users.settings.updateImap
    intent: Update IMAP settings
    question: How do I turn IMAP on or off for a user?
  - id: gmail.users.settings.getImap
    intent: Get IMAP settings
    question: Are IMAP settings enabled for a user's account?
  - id: gmail.users.settings.updateVacation
    intent: Update vacation responder settings
    question: How do I turn on an auto-reply for a user?
  - id: gmail.users.settings.getVacation
    intent: Get vacation responder settings
    question: Is the vacation responder on for a user's mailbox?
  - id: gmail.users.settings.getAutoForwarding
    intent: Get auto-forwarding settings
    question: Is email forwarding enabled for a user's account?
  phrasing_ops: 79
  slug: google-gmail-users-api
artifact_total: 23
asyncapis:
- description: ''
  name: Google Gmail Push Notifications
  slug: google-gmail-push-notifications
collections:
- collection_type: postman
  name: Google Gmail API
  slug: postman-google-gmail-gmail-api
- collection_type: open
  name: Google Gmail API
  slug: open-google-gmail-gmail-api
- collection_type: open
  name: Google Gmail API
  slug: open-openapi
common:
- group: other
  href: https://artifacts.apis.io/google-gmail/capabilities/google-gmail-capability-edges.yml
  title: Google Gmail Business Capability Map
  type: CapabilityMap
  url: capabilities/google-gmail-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: design
  href: https://artifacts.apis.io/google-gmail/rules/google-gmail-rules.yml
  title: ''
  type: Spectral
  url: rules/google-gmail-rules.yml
- group: design
  href: https://artifacts.apis.io/google-gmail/rules/google-gmail-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-gmail-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-gmail/json-ld/google-gmail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-gmail-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-gmail/vocabulary/google-gmail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-gmail-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-gmail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-gmail/data-model/google-gmail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-gmail-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-gmail/changelog/google-gmail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-gmail-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-gmail/conventions/google-gmail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-gmail-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-gmail/lifecycle/google-gmail-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-gmail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-gmail/lifecycle/google-gmail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-gmail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-gmail/errors/google-gmail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-gmail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-gmail/conformance/google-gmail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-gmail-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-gmail/llms/google-gmail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-gmail-llms.txt
- group: build
  href: https://artifacts.apis.io/google-gmail/mcp/google-gmail-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-gmail-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-gmail/mcp/google-gmail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-gmail-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-gmail/well-known/google-gmail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-gmail-security.txt
- group: agent
  href: https://artifacts.apis.io/google-gmail/well-known/google-gmail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-gmail-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-gmail/hosts/google-gmail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-gmail-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-gmail/packages/google-gmail-packages.yml
  title: ''
  type: SDKs
  url: packages/google-gmail-packages.yml
- group: build
  href: https://artifacts.apis.io/google-gmail/packages/google-gmail-packages.yml
  title: ''
  type: Packages
  url: packages/google-gmail-packages.yml
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-469134422:1794455800426751
- group: auth
  href: https://artifacts.apis.io/google-gmail/authentication/google-gmail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-gmail-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-gmail/scopes/google-gmail-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-gmail-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/google-gmail/plans/google-gmail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-gmail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-gmail/rate-limits/google-gmail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-gmail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-gmail/finops/google-gmail-finops.yml
  title: ''
  type: FinOps
  url: finops/google-gmail-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-gmail/overview
- group: agent
  href: https://artifacts.apis.io/google-gmail/agentic-access/google-gmail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-gmail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-gmail/security/google-gmail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-gmail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-gmail/security/google-gmail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-gmail-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/workspace/gmail
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/gmail/api/guides
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/workspace/gmail/api
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/workspace/gmail/api/auth/about-auth
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/workspace/gmail/api/reference/quota
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/workspace/gmail/api/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/workspace/gmail/api/release-notes
- group: design
  href: https://artifacts.apis.io/google-gmail/json-ld/json-ld.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json-ld.jsonld
- group: company
  title: ''
  type: Blog
  url: https://blog.google/products/gmail/rss/
- group: commercial
  href: https://artifacts.apis.io/google-gmail/terms/google-gmail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-gmail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-gmail/privacy/google-gmail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-gmail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-gmail/eligibility/google-gmail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-gmail-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-gmail/data-license/google-gmail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-gmail-data-license.yml
created: '2026-03-13'
description: The Gmail API lets you view and manage Gmail mailbox data like threads, messages, and labels. It provides RESTful access to Gmail mailboxes, supporting message sending, drafting, organizing with labels, managing settings, and push notifications for mailbox changes. The API uses OAuth 2.0 for authorization and supports both user and service account authentication for Google Workspace domains.
finops:
- has_sources: true
  method: derived
  name: Google Gmail Finops
  primary_unit: ''
  service_category: ''
  slug: google-gmail-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-gmail.png
jsonld:
- class_count: 85
  name: Google Gmail Context
  property_count: 179
  slug: google-gmail-context
- class_count: 6
  name: Json Ld Context
  property_count: 5
  slug: json-ld
layout: provider
mcp_servers:
- description: Remote MCP server at gmailmcp.googleapis.com requiring OAuth; 23 tools listed.
  name: Gmail MCP server
  slug: gmail-mcp-server
modified: '2026-09-16'
name: Google Gmail
nav: Providers
network: true
overview: 'Google Gmail publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Domains API, Domain Stats API, Users API, and 1 more. Tagged areas include Drafts, Email, Gmail, Google, and Google Workspace.


  The Google Gmail catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Google Gmail''s developer surface includes sandbox, changelog, authentication, developer portal, getting-started guide, documentation, pricing, and 44 more developer resources.'
plans:
- name: Google Gmail Plans Pricing
  plan_count: 2
  slug: google-gmail-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 7
  name: Google Gmail Rate Limits
  slug: google-gmail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Gmail — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-gmail-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Gmail API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 7
  slug: google-gmail-rules
scopes:
- name: Google Gmail Scopes
  scope_count: 30
  slug: google-gmail-scopes
  summary_line: 30 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.37
  coverage:
    artifact_dirs: 47
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 68.7
    discoverability: 80.0
    operational_transparency: 78.6
  previous_composite: 70.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-gmail/google-gmail-2026-06-20T182205.png
security:
- kind: authentication
  name: Google Gmail Authentication
  slug: google-gmail-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Gmail Domain Security
  slug: google-gmail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Gmail Vulnerability Disclosure
  slug: google-gmail-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: send-gmail-email
  slug: google-gmail-send-email
  url: https://artifacts.apis.io/google-gmail/skills/google-gmail-send-email.md
- name: triage-gmail-inbox
  slug: google-gmail-triage-inbox
  url: https://artifacts.apis.io/google-gmail/skills/google-gmail-triage-inbox.md
slug: google-gmail
tags:
- Drafts
- Email
- Gmail
- Google
- Google Workspace
- Labels
- Messaging
- Threads
website: https://www.google.com/
---
