---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 111
  human_in_the_loop: 1
  name: Kommo Agentic Access
  operation_count: 176
  slug: kommo-agentic-access
  summary_line: 176 operations · 111 acting · 1 human-in-the-loop
api_count: 6
apis:
- baseURL_template: https://{subdomain}.kommo.com
  baseurl_source: spec_template
  description: The Account API from Kommo — 1 operation(s) for account.
  name: Kommo Account API
  slug: kommo-account-api
- baseURL: https://airewriter.kommo.com
  baseurl_source: declared
  description: The Agent API from Kommo — 1 operation(s) for agent.
  name: Kommo Agent API
  slug: kommo-agent-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Bots API from Kommo — 5 operation(s) for bots.
  name: Kommo Bots API
  slug: kommo-bots-api
- baseURL_template: https://{subdomain}.kommo.com
  baseurl_source: spec_template
  description: The Calls API from Kommo — 1 operation(s) for calls.
  name: Kommo Calls API
  slug: kommo-calls-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Catalog API from Kommo — 1 operation(s) for catalog.
  name: Kommo Catalog API
  slug: kommo-catalog-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Catalogs API from Kommo — 8 operation(s) for catalogs.
  name: Kommo Catalogs API
  slug: kommo-catalogs-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The Chats Api API from Kommo — 1 operation(s) for chats api.
  name: Kommo Chats API
  slug: kommo-chats-api-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The Chats API from Kommo — 6 operation(s) for chats.
  name: Kommo Chats API
  slug: kommo-chats-api
- baseURL_template: https://{subdomain}.kommo.com
  baseurl_source: spec_template
  description: The Companies API from Kommo — 2 operation(s) for companies.
  name: Kommo Companies API
  slug: kommo-companies-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The Connect API from Kommo — 1 operation(s) for connect.
  name: Kommo Connect API
  slug: kommo-connect-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Contacts API from Kommo — 3 operation(s) for contacts.
  name: Kommo Contacts API
  slug: kommo-contacts-api
- baseURL_template: https://{subdomain}.kommo.com
  baseurl_source: spec_template
  description: The Continue API from Kommo — 1 operation(s) for continue.
  name: Kommo Continue API
  slug: kommo-continue-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Custom Fields API from Kommo — 6 operation(s) for custom fields.
  name: Kommo Custom Fields API
  slug: kommo-custom-fields-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The Delivery Status API from Kommo — 1 operation(s) for delivery status.
  name: Kommo Delivery Status API
  slug: kommo-delivery-status-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The Disconnect API from Kommo — 1 operation(s) for disconnect.
  name: Kommo Disconnect API
  slug: kommo-disconnect-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Events API from Kommo — 4 operation(s) for events.
  name: Kommo Events API
  slug: kommo-events-api
- baseURL_template: https://{subdomain}.kommo.com
  baseurl_source: spec_template
  description: The Files API from Kommo — 6 operation(s) for files.
  name: Kommo Files API
  slug: kommo-files-api
- baseURL_template: https://{subdomain}.kommo.com
  baseurl_source: spec_template
  description: The Kommo Api References API from Kommo — 2 operation(s) for kommo api references.
  name: Kommo Kommo Api References API
  slug: kommo-kommo-api-references-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Leads API from Kommo — 18 operation(s) for leads.
  name: Kommo Leads API
  slug: kommo-leads-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Link API from Kommo — 1 operation(s) for link.
  name: Kommo Link API
  slug: kommo-link-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Links API from Kommo — 1 operation(s) for links.
  name: Kommo Links API
  slug: kommo-links-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Notes API from Kommo — 5 operation(s) for notes.
  name: Kommo Notes API
  slug: kommo-notes-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Oauth2 API from Kommo — 1 operation(s) for oauth2.
  name: Kommo Oauth2 API
  slug: kommo-oauth2-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The Origin API from Kommo — 7 operation(s) for origin.
  name: Kommo Origin API
  slug: kommo-origin-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The React API from Kommo — 1 operation(s) for react.
  name: Kommo React API
  slug: kommo-react-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Roles API from Kommo — 2 operation(s) for roles.
  name: Kommo Roles API
  slug: kommo-roles-api
- baseURL_template: https://{your-drive}.kommo.com
  baseurl_source: spec_template
  description: The Sessions API from Kommo — 1 operation(s) for sessions.
  name: Kommo Sessions API
  slug: kommo-sessions-api
- baseURL: https://airewriter.kommo.com
  baseurl_source: declared
  description: The Sources API from Kommo — 5 operation(s) for sources.
  name: Kommo Sources API
  slug: kommo-sources-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Tags API from Kommo — 1 operation(s) for tags.
  name: Kommo Tags API
  slug: kommo-tags-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Talks API from Kommo — 5 operation(s) for talks.
  name: Kommo Talks API
  slug: kommo-talks-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Tasks API from Kommo — 2 operation(s) for tasks.
  name: Kommo Tasks API
  slug: kommo-tasks-api
- baseURL: https://amojo.kommo.com/v2/origin/custom/
  baseurl_source: declared
  description: The Typing API from Kommo — 1 operation(s) for typing.
  name: Kommo Typing API
  slug: kommo-typing-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Unlink API from Kommo — 1 operation(s) for unlink.
  name: Kommo Unlink API
  slug: kommo-unlink-api
- baseURL_template: https://{your-drive}.kommo.com
  baseurl_source: spec_template
  description: The Upload API from Kommo — 1 operation(s) for upload.
  name: Kommo Upload API
  slug: kommo-upload-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Users API from Kommo — 4 operation(s) for users.
  name: Kommo Users API
  slug: kommo-users-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Webhooks API from Kommo — 1 operation(s) for webhooks.
  name: Kommo Webhooks API
  slug: kommo-webhooks-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Website Buttons API from Kommo — 4 operation(s) for website buttons.
  name: Kommo Website Buttons API
  slug: kommo-website-buttons-api
- baseURL_template: https://{subdominio}.kommo.com
  baseurl_source: spec_template
  description: The Widgets API from Kommo — 2 operation(s) for widgets.
  name: Kommo Widgets API
  slug: kommo-widgets-api
artifact_total: 43
asyncapis:
- description: ''
  name: Kommo Webhooks
  slug: kommo-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kommo/capabilities/kommo-capability-edges.yml
  title: Kommo Business Capability Map
  type: CapabilityMap
  url: capabilities/kommo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kommo/agentic-access/kommo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kommo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kommo/rules/kommo-rules.yml
  title: ''
  type: Spectral
  url: rules/kommo-rules.yml
- group: design
  href: https://artifacts.apis.io/kommo/asyncapi/kommo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kommo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kommo/conventions/kommo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kommo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kommo/authentication/kommo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kommo-authentication.yml
- group: design
  href: https://artifacts.apis.io/kommo/errors/kommo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kommo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kommo/conformance/kommo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kommo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kommo/llms/kommo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kommo-llms.txt
- group: agent
  href: https://artifacts.apis.io/kommo/well-known/kommo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kommo-well-known.yml
- group: other
  href: https://artifacts.apis.io/kommo/hosts/kommo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kommo-hosts.yml
- group: other
  href: https://artifacts.apis.io/kommo/vendors/kommo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kommo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kommo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.kommo.com/
- group: auth
  title: ''
  type: Security
  url: https://www.kommo.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kommo.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://www.kommo.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kommo-crm
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kommo.com/recipes
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.kommo.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.kommo.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kommo.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.kommo.com/reference/your-drive
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kommo.com/
- group: auth
  href: https://artifacts.apis.io/kommo/security/kommo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kommo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kommo.com/
created: '2026-11-15'
description: Kommo provides an AI‑powered CRM platform that automates sales and messaging across multiple channels. It offers tools such as unified inbox, sales bot, AI agents, and integrations with WhatsApp, Instagram, TikTok, and Facebook Messenger. The service supports private integrations, webhooks, OAuth 2.0, and long‑lived tokens for developers building custom workflows. Kommo targets businesses in retail, healthcare, fitness, and entertainment, delivering a unified view of customer interactions and AI‑driven insights.
image: https://www.kommo.com/images/main/og-ai-crm.png
layout: provider
modified: '2026-11-15'
name: Kommo
nav: Providers
network: true
overview: 'Kommo publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Account API, Agent API, Bots API, and 35 more. Tagged areas include CRM, Artificial Intelligence, Sales, Messaging, and Integration.


  The Kommo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kommo''s developer surface includes authentication, support, changelog, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Kommo API Rules
  rule_count: 40
  severity_counts:
    error: 24
    hint: 0
    info: 4
    warn: 12
  slug: kommo-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.72
  coverage:
    artifact_dirs: 21
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 64.2
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 38
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kommo/kommo-2026-12-08T223258.png
security:
- kind: authentication
  name: Kommo Authentication
  slug: kommo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kommo Domain Security
  slug: kommo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kommo
tags:
- CRM
- Artificial Intelligence
- Sales
- Messaging
- Integration
website: https://kommo.com/
---
