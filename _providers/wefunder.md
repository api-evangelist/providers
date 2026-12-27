---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 3
  name: Wefunder Agentic Access
  operation_count: 48
  slug: wefunder-agentic-access
  summary_line: 48 operations · 24 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Activity API from Wefunder — 3 operation(s) for activity.
  name: Wefunder Activity API
  phrasing_intents:
  - id: listActivity
    intent: List actions taken by authorized apps
    question: What has my connected app done since a given date?
  - id: listConnectedApps
    intent: List apps I've authorized
    question: Which apps have I authorized to access my account?
  - id: revokeConnectedApp
    intent: Revoke a connected app
    question: How do I revoke an app's access to my account?
  phrasing_ops: 3
  slug: wefunder-activity-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Attribution API from Wefunder — 2 operation(s) for attribution.
  name: Wefunder Attribution API
  phrasing_intents:
  - id: getAttributionStats
    intent: Get aggregate attribution stats for a campaign
    question: How has my marketing performed across UTM sources for a campaign?
  - id: listAttributedInvestments
    intent: List investments attributed to a campaign
    question: Which investors came in through my marketing campaigns?
  phrasing_ops: 2
  slug: wefunder-attribution-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Attribution Partners API from Wefunder — 5 operation(s) for attribution partners.
  name: Wefunder Attribution Partners API
  phrasing_intents:
  - id: getAttributionMe
    intent: Get my marketing partner profile
    question: Which campaigns am I allowed to track as a marketing partner?
  - id: listAttributionCampaigns
    intent: List campaigns I can access for attribution
    question: Which campaigns can I see attribution data for?
  - id: registerAsPartner
    intent: Register as a marketing partner
    question: How do I become a marketing partner?
  - id: listPartnerInvites
    intent: List my partner invites
    question: Which partner invites have I sent or received?
  - id: createPartnerInvite
    intent: Invite a founder as a partner
    question: How do I invite a founder to share my campaign attribution?
  - id: revokePartnerInvite
    intent: Revoke a pending partner invite
    question: Can I cancel a partner invite I sent?
  phrasing_ops: 6
  slug: wefunder-attribution-partners-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Attribution Webhooks API from Wefunder — 5 operation(s) for attribution webhooks.
  name: Wefunder Attribution Webhooks API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List attribution webhook subscriptions
    question: Which attribution webhooks are subscribed to my campaign?
  - id: createWebhookSubscription
    intent: Subscribe a webhook to attribution events
    question: How do I get attribution data pushed to my server when investments change?
  - id: getWebhookSubscription
    intent: Get an attribution webhook subscription
    question: What events and delivery history does one attribution webhook have?
  - id: deleteWebhookSubscription
    intent: Deactivate an attribution webhook
    question: How do I stop a webhook from receiving attribution events?
  - id: testWebhookSubscription
    intent: Send a test attribution webhook
    question: Can I check my webhook endpoint is working before real events arrive?
  - id: regenerateWebhookSecret
    intent: Rotate an attribution webhook's signing secret
    question: How do I rotate the HMAC secret on a webhook subscription?
  - id: reactivateWebhookSubscription
    intent: Reactivate a failed attribution webhook
    question: How do I bring back a webhook that was disabled after failed deliveries?
  phrasing_ops: 7
  slug: wefunder-attribution-webhooks-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Campaigns API from Wefunder — 1 operation(s) for campaigns.
  name: Wefunder Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List my fundraising campaigns
    question: Which fundraising campaigns do I have as a founder?
  phrasing_ops: 1
  slug: wefunder-campaigns-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Explore API from Wefunder — 2 operation(s) for explore.
  name: Wefunder Explore API
  phrasing_intents:
  - id: listOfferings
    intent: Browse companies on the Explore page
    question: Which companies are featured on the Explore page?
  - id: getOffering
    intent: Get a company's Explore offering
    question: Can I look up one company's offering by its external id?
  phrasing_ops: 2
  slug: wefunder-explore-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Intents API from Wefunder — 2 operation(s) for intents.
  name: Wefunder Intents API
  phrasing_intents:
  - id: createIntent
    intent: Propose a dangerous action for human approval
    question: How do I get a dangerous action approved by a human?
  - id: listIntents
    intent: List dangerous or irreversible actions proposed
    question: Which dangerous actions have I proposed that are still pending?
  - id: getIntent
    intent: Check the status of a proposed intent
    question: Has a proposed intent been approved yet?
  phrasing_ops: 3
  slug: wefunder-intents-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Investments API from Wefunder — 1 operation(s) for investments.
  name: Wefunder Investments API
  phrasing_intents:
  - id: listInvestments
    intent: List my investments
    question: Which companies have I invested in?
  phrasing_ops: 1
  slug: wefunder-investments-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Syndicate Deals API from Wefunder — 5 operation(s) for syndicate deals.
  name: Wefunder Syndicate Deals API
  phrasing_intents:
  - id: listSyndicateDeals
    intent: List a syndicate's fundraise deals
    question: Which fundraise deals are in my syndicate?
  - id: getSyndicateDeal
    intent: Get a syndicate deal's details
    question: Who invested in a specific syndicate deal?
  - id: listSyndicateDealInvestors
    intent: List investors in a syndicate deal
    question: Which syndicate members invested in a deal?
  - id: closeSyndicateDeal
    intent: Close a syndicate deal
    question: How do I close a syndicate fundraise?
  - id: finalizeSyndicateDeal
    intent: Finalize a syndicate deal
    question: How do I finalize a syndicate fundraise?
  phrasing_ops: 5
  slug: wefunder-syndicate-deals-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Syndicate Members API from Wefunder — 12 operation(s) for syndicate members.
  name: Wefunder Syndicate Members API
  phrasing_intents:
  - id: listSyndicateMembers
    intent: List syndicate members
    question: Who are the members of my syndicate?
  - id: inviteSyndicateMember
    intent: Invite someone to a syndicate
    question: How do I invite a new person to my syndicate by email?
  - id: updateSyndicateMember
    intent: Update a syndicate member's title or carry
    question: Can I change a syndicate member's title or carry override?
  - id: removeSyndicateMember
    intent: Remove a syndicate member
    question: How do I remove someone from my syndicate?
  - id: approveSyndicateMember
    intent: Approve a syndicate applicant
    question: How do I approve someone who applied to join my syndicate?
  - id: hideSyndicateMember
    intent: Exile a syndicate member
    question: How do I exile a syndicate member?
  - id: promoteSyndicateMember
    intent: Promote a syndicate member to admin
    question: How do I make a syndicate member an admin?
  - id: demoteSyndicateMember
    intent: Demote a syndicate admin to operator
    question: How do I take admin rights away from a syndicate member?
  phrasing_ops: 13
  slug: wefunder-syndicate-members-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Syndicate Statistics API from Wefunder — 1 operation(s) for syndicate statistics.
  name: Wefunder Syndicate Statistics API
  phrasing_intents:
  - id: getSyndicateStatistics
    intent: Get syndicate statistics
    question: How many investors and deals does a syndicate have?
  phrasing_ops: 1
  slug: wefunder-syndicate-statistics-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Syndicates API from Wefunder — 2 operation(s) for syndicates.
  name: Wefunder Syndicates API
  phrasing_intents:
  - id: listSyndicates
    intent: List syndicates I manage
    question: Which syndicates can I manage?
  - id: getSyndicate
    intent: Get a syndicate's details
    question: What are the settings and team of a syndicate?
  - id: updateSyndicate
    intent: Update a syndicate's name, description or tagline
    question: Can I rename a syndicate or change its description?
  phrasing_ops: 3
  slug: wefunder-syndicates-api
- baseURL: https://api.wefunder.com
  baseurl_source: declared
  description: The Users API from Wefunder — 1 operation(s) for users.
  name: Wefunder Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user's profile
    question: What name and email are on my account?
  phrasing_ops: 1
  slug: wefunder-users-api
artifact_total: 38
asyncapis:
- description: ''
  name: Wefunder Webhooks
  slug: wefunder-webhooks
collections:
- collection_type: open
  name: Wefunder API v2 Activity API
  slug: open-wefunder-activity-api
- collection_type: open
  name: Wefunder API v2 Activity Attribution API
  slug: open-wefunder-attribution-api
- collection_type: open
  name: Wefunder API v2 Activity Attribution Partners API
  slug: open-wefunder-attribution-partners-api
- collection_type: open
  name: Wefunder API v2 Activity Attribution Webhooks API
  slug: open-wefunder-attribution-webhooks-api
- collection_type: open
  name: Wefunder API v2 Activity Campaigns API
  slug: open-wefunder-campaigns-api
- collection_type: open
  name: Wefunder API v2 Activity Explore API
  slug: open-wefunder-explore-api
- collection_type: open
  name: Wefunder API v2 Activity Intents API
  slug: open-wefunder-intents-api
- collection_type: open
  name: Wefunder API v2 Activity Investments API
  slug: open-wefunder-investments-api
- collection_type: open
  name: Wefunder API v2 Activity Syndicate Deals API
  slug: open-wefunder-syndicate-deals-api
- collection_type: open
  name: Wefunder API v2 Activity Syndicate Members API
  slug: open-wefunder-syndicate-members-api
- collection_type: open
  name: Wefunder API v2 Activity Syndicate Statistics API
  slug: open-wefunder-syndicate-statistics-api
- collection_type: open
  name: Wefunder API v2 Activity Syndicates API
  slug: open-wefunder-syndicates-api
- collection_type: open
  name: Wefunder API v2 Activity Users API
  slug: open-wefunder-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/wefunder/plans/wefunder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wefunder-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wefunder/capabilities/wefunder-capability-edges.yml
  title: Wefunder Business Capability Map
  type: CapabilityMap
  url: capabilities/wefunder-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/wefunder/overlays/wefunder-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wefunder-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/wefunder/security/wefunder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wefunder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wefunder.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wefunder.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wefunder.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Wefunder/wefunder-node#quickstart-server-to-server
- group: operate
  title: ''
  type: Support
  url: https://help.wefunder.com
- group: company
  title: ''
  type: Blog
  url: https://wefunder.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wefunder
- group: commercial
  title: ''
  type: Pricing
  url: https://wefunder.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wefunder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wefunder.com/terms#privacy
- group: start
  title: ''
  type: SignUp
  url: https://wefunder.com/signup
- group: build
  href: https://artifacts.apis.io/wefunder/packages/wefunder-packages.yml
  title: ''
  type: Packages
  url: packages/wefunder-packages.yml
- group: build
  href: https://artifacts.apis.io/wefunder/packages/wefunder-packages.yml
  title: ''
  type: SDKs
  url: packages/wefunder-packages.yml
- group: agent
  href: https://artifacts.apis.io/wefunder/well-known/wefunder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wefunder-well-known.yml
- group: agent
  href: https://artifacts.apis.io/wefunder/mcp/wefunder-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wefunder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wefunder/llms/wefunder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wefunder-llms.txt
- group: design
  href: https://artifacts.apis.io/wefunder/conformance/wefunder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wefunder-conformance.yml
- group: design
  href: https://artifacts.apis.io/wefunder/errors/wefunder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wefunder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wefunder/lifecycle/wefunder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wefunder-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/wefunder/sandbox/wefunder-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wefunder-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wefunder/conventions/wefunder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wefunder-conventions.yml
- group: design
  href: https://artifacts.apis.io/wefunder/conventions/wefunder-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wefunder-conventions.yml
- group: design
  href: https://artifacts.apis.io/wefunder/asyncapi/wefunder-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wefunder-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wefunder/data-model/wefunder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wefunder-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wefunder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wefunder/agentic-access/wefunder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wefunder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wefunder/authentication/wefunder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wefunder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wefunder/scopes/wefunder-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wefunder-scopes.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wefunder/agent-plugin
created: '2026-07-17'
description: Wefunder is the largest SEC-registered funding portal, the home of the Community Round — a Public Benefit Corporation (YC W13) that has helped 4,400+ founders raise over $1B from more than one million everyday investors since 2012, with notable raises from Mercury, Substack, and Replit. Its OAuth 2.0 Wefunder API v2 (api.wefunder.com) exposes public offerings, investments, campaigns, syndicates, write intents, and campaign attribution with signed webhooks, backed by an official TypeScript SDK (@wefunder/sdk) and PKCE-first authorization.
finops:
- has_sources: true
  method: derived
  name: Wefunder Finops
  primary_unit: of funds successfully raised
  service_category: ''
  slug: wefunder-finops
  template: false
image: https://wefunder.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Wefunder
nav: Providers
network: true
overview: 'Wefunder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Activity API, Attribution API, Attribution Partners API, and 10 more. Tagged areas include Company, Crowdfunding, Equity Crowdfunding, Investing, and Fintech.


  The Wefunder catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wefunder''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Wefunder Plans Pricing
  plan_count: 4
  slug: wefunder-plans-pricing
- name: Wefunder Price Estimates
  plan_count: 0
  slug: wefunder-price-estimates
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Wefunder API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 14
  slug: wefunder-rules
scopes:
- name: Wefunder Scopes
  scope_count: 16
  slug: wefunder-scopes
  summary_line: 16 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 16.6
      score: 26.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.05
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 60.8
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wefunder/wefunder-2026-08-17T082859.png
security:
- kind: authentication
  name: Wefunder Authentication
  slug: wefunder-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Wefunder Domain Security
  slug: wefunder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Track campaign attribution with webhooks
  slug: wefunder-attribution-webhooks
  url: https://artifacts.apis.io/wefunder/skills/wefunder-attribution-webhooks.md
- name: Browse public offerings on Wefunder
  slug: wefunder-browse-offerings
  url: https://artifacts.apis.io/wefunder/skills/wefunder-browse-offerings.md
- name: Manage a Wefunder syndicate
  slug: wefunder-manage-syndicate
  url: https://artifacts.apis.io/wefunder/skills/wefunder-manage-syndicate.md
slug: wefunder
tags:
- Company
- Crowdfunding
- Equity Crowdfunding
- Investing
- Fintech
- Startups
- Fundraising
- Syndicates
- Regulation Crowdfunding
website: https://wefunder.com
---
