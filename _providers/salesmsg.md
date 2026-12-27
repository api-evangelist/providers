---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 230
  human_in_the_loop: 2
  name: Salesmsg Agentic Access
  operation_count: 417
  slug: salesmsg-agentic-access
  summary_line: 417 operations · 230 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Public API for SalesMessage providing messaging and call automation
  name: SalesMessage Public API
  slug: salesmessage-public-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: The Analytics APIs provide access to statistics and performance data across messages, conversations, contacts, calls, and conversions. Use these endpoints to retrieve time-series charts and aggregated
  name: Salesmsg Analytics API
  slug: salesmsg-analytics-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Attachments
  name: Salesmsg Attachments API
  slug: salesmsg-attachments-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: 'The SalesMessage APIs are used to implement the standard account workflows. Supported authorization methods include: Personal Access Token (PAT) and OAuth2.<br><br>In both, you acquire an Access Token'
  name: Salesmsg Authorization API
  slug: salesmsg-authorization-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Billing
  name: Salesmsg Billing API
  slug: salesmsg-billing-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Broadcasts
  name: Salesmsg Broadcasts API
  slug: salesmsg-broadcasts-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Broadcasts Recurring
  name: Salesmsg Broadcasts Recurring API
  slug: salesmsg-broadcasts-recurring-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Call History
  name: Salesmsg Call History API
  slug: salesmsg-call-history-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Contact Import
  name: Salesmsg Contact Import API
  slug: salesmsg-contact-import-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Contacts are users added to the system and who you’re in contact with within your application.<br><br> Contacts block serves as a contact book for conversations, a crm for interacting with leads, a co
  name: Salesmsg Contacts API
  slug: salesmsg-contacts-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: When the first private message is sent to an app user or received from an app user, a conversation is automatically created for them. The SalesMessage Conversations API includes endpoints related to w
  name: Salesmsg Conversations API
  slug: salesmsg-conversations-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Conversions
  name: Salesmsg Conversions API
  slug: salesmsg-conversions-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Custom fields API brings the ability to personalize a message even more through saving valuable dynamic information in custom properties. Custom properties are the best way to save unique contact info
  name: Salesmsg Custom Fields API
  slug: salesmsg-custom-fields-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Follow Up
  name: Salesmsg Follow Up API
  slug: salesmsg-follow-up-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Groups
  name: Salesmsg Groups API
  slug: salesmsg-groups-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Integrations
  name: Salesmsg Integrations API
  slug: salesmsg-integrations-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Keywords
  name: Salesmsg Keywords API
  slug: salesmsg-keywords-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: SalesMsg’s Messages API allows for sending and receiving SMS messages to and from any user within the system. <br><br>Send regular texts, share images and gifs, url links, hyperlinks to book appointme
  name: Salesmsg Messages API
  slug: salesmsg-messages-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Numbers
  name: Salesmsg Numbers API
  slug: salesmsg-numbers-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Numbers Landline
  name: Salesmsg Numbers Landline API
  slug: salesmsg-numbers-landline-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Off Hours
  name: Salesmsg Off Hours API
  slug: salesmsg-off-hours-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Opt-In Data Files
  name: Salesmsg Opt-In Data Files API
  slug: salesmsg-opt-in-data-files-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Organizations Agency
  name: Salesmsg Organizations Agency API
  slug: salesmsg-organizations-agency-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Organizations
  name: Salesmsg Organizations API
  slug: salesmsg-organizations-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Organizations Invitations
  name: Salesmsg Organizations Invitations API
  slug: salesmsg-organizations-invitations-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Role Permissions
  name: Salesmsg Role Permissions API
  slug: salesmsg-role-permissions-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Saved replies represent short templates of message fragments that can be used during message composition. They are created, saved and triggered using shortcuts. Saved replies can be used within variou
  name: Salesmsg Saved Replies API
  slug: salesmsg-saved-replies-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: SalesMsg’s Tags API is for creating tags and adding them to your contacts. <br><br>Tags serve for identification of contacts and searching for contacts via associated tags, filtering messages, analyti
  name: Salesmsg Tags API
  slug: salesmsg-tags-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Teams are message inboxes which can be viewed by multiple authorized users, also called team members. Team members are users who have access to a particular inbox. <br><br>Team members can invite a us
  name: Salesmsg Teams API
  slug: salesmsg-teams-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: TollFree
  name: Salesmsg Toll Free API
  slug: salesmsg-tollfree-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Triggers
  name: Salesmsg Triggers API
  slug: salesmsg-triggers-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: The user is the one that is associated with the authorization within the system. It is the currently authorized, authenticated user having a token. Users belong to the system and are not visible by ot
  name: Salesmsg Users API
  slug: salesmsg-users-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Voice
  name: Salesmsg Voice API
  slug: salesmsg-voice-api
- baseURL: https://api.salesmessage.com/pub/v2.3
  baseurl_source: declared
  description: Website Chat
  name: Salesmsg Website Chat API
  slug: salesmsg-website-chat-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/salesmsg/capabilities/salesmsg-capability-edges.yml
  title: Salesmsg Business Capability Map
  type: CapabilityMap
  url: capabilities/salesmsg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/salesmsg/agentic-access/salesmsg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesmsg-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/salesmsg/plans/salesmsg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesmsg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salesmsg/rules/salesmsg-rules.yml
  title: ''
  type: Spectral
  url: rules/salesmsg-rules.yml
- group: design
  href: https://artifacts.apis.io/salesmsg/json-ld/salesmsg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salesmsg-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesmsg/vocabulary/salesmsg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesmsg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/salesmsg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salesmsg/data-model/salesmsg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesmsg-data-model.yml
- group: operate
  href: https://artifacts.apis.io/salesmsg/changelog/salesmsg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/salesmsg-changelog.yml
- group: auth
  href: https://artifacts.apis.io/salesmsg/authentication/salesmsg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesmsg-authentication.yml
- group: design
  href: https://artifacts.apis.io/salesmsg/errors/salesmsg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesmsg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesmsg/conformance/salesmsg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesmsg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salesmsg/llms/salesmsg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesmsg-llms.txt
- group: auth
  href: https://artifacts.apis.io/salesmsg/well-known/salesmsg-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/salesmsg-help-security.txt
- group: agent
  href: https://artifacts.apis.io/salesmsg/well-known/salesmsg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesmsg-well-known.yml
- group: other
  href: https://artifacts.apis.io/salesmsg/hosts/salesmsg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salesmsg-hosts.yml
- group: other
  href: https://artifacts.apis.io/salesmsg/vendors/salesmsg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salesmsg-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.salesmessage.com/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesmessage.com/terms-of-use
- group: operate
  href: https://help.salesmessage.com/
  title: ''
  type: Support
  url: https://help.salesmessage.com/?_gl=1*j9obxk*_gcl_au*MTEyMjk2NDI2OC4xNzcwNjI2NDY1LjY0NTYxMjAzMy4xNzc3NDExOTI2LjE3Nzc0MTE5MzI.
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesmessage.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesmessage.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesmessage.com/category/news
- group: start
  title: ''
  type: Login
  url: https://app.salesmessage.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.salesmessage.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.salesmessage.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.salesmessage.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.salesmessage.com/getting-started#
- group: docs
  title: ''
  type: Documentation
  url: https://help.salesmessage.com/
- group: docs
  title: ''
  type: APIReference
  url: https://app.salesmessage.com/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesmessage
- group: auth
  href: https://artifacts.apis.io/salesmsg/security/salesmsg-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/salesmsg-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/salesmsg/security/salesmsg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesmsg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salesmessage.com/
created: '2026-11-15'
description: Salesmsg provides a business texting and calling platform for revenue teams, enabling SMS outreach, voice calls, AI‑driven agents, and deep CRM integrations. The service offers features such as workflow automation, analytics, and compliance tools, targeting sales and support organizations to improve customer engagement and drive revenue growth.
image: https://cdn.prod.website-files.com/61e005adf5b93f9f89f0ddd4/629bdf8ff3d28f224ebc3e3d_og-1200.png
jsonld:
- class_count: 62
  name: Salesmsg Context
  property_count: 356
  slug: salesmsg-context
layout: provider
modified: '2026-11-15'
name: Salesmsg
nav: Providers
network: true
overview: 'Salesmsg publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Analytics API, Attachments API, Authorization API, and 31 more. Tagged areas include Business Texting, Business Calling, CRM Integration, AI Agents, and Revenue Teams.


  The Salesmsg catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Salesmsg''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 27 more developer resources.'
plans:
- name: Salesmsg Plans Pricing
  plan_count: 3
  slug: salesmsg-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Salesmsg API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 13
  slug: salesmsg-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.32
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 55.8
    developer_ergonomics: 57.6
    discoverability: 85.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Salesmsg Authentication
  slug: salesmsg-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Salesmsg Domain Security
  slug: salesmsg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Salesmsg Trust Center
  slug: salesmsg-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: salesmsg-create-and-optin-contact
  slug: salesmsg-create-and-optin-contact
  url: https://artifacts.apis.io/salesmsg/skills/salesmsg-create-and-optin-contact.md
- name: salesmsg-create-and-retrieve-broadcast
  slug: salesmsg-create-and-retrieve-broadcast
  url: https://artifacts.apis.io/salesmsg/skills/salesmsg-create-and-retrieve-broadcast.md
slug: salesmsg
tags:
- Business Texting
- Business Calling
- CRM Integration
- AI Agents
- Revenue Teams
- Customer Service
website: https://salesmessage.com/
---
