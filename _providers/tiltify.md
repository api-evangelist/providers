---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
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
- acting_count: 11
  human_in_the_loop: 3
  name: Tiltify Agentic Access
  operation_count: 175
  slug: tiltify-agentic-access
  summary_line: 175 operations · 11 acting · 3 human-in-the-loop
api_count: 6
apis:
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: Auction House endpoints
  name: Tiltify Auction House API
  slug: tiltify-auction-house-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The donation API from Tiltify, for donation.
  name: Tiltify Donation API
  slug: tiltify-donation-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: Relay endpoints
  name: Tiltify Legacy Relay API
  slug: tiltify-legacy-relay-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: Personal Campaign endpoints
  name: Tiltify Personal Campaign API
  slug: tiltify-personal-campaign-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: Webhook endpoints
  name: Tiltify Webhook API
  slug: tiltify-webhook-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The Campaign API from Tiltify, for campaign.
  name: Tiltify Campaign API
  slug: tiltify-campaign-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The cause API from Tiltify, for cause.
  name: Tiltify Cause API
  slug: tiltify-cause-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The fact API from Tiltify, for fact.
  name: Tiltify Fact API
  slug: tiltify-fact-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The fundraising_event API from Tiltify, for fundraising_event.
  name: Tiltify Fundraising Event API
  slug: tiltify-fundraising-event-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The OAuth API from Tiltify, for oauth.
  name: Tiltify OAuth API
  slug: tiltify-oauth-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The Team API from Tiltify, for team.
  name: Tiltify Team API
  slug: tiltify-team-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The team_campaign API from Tiltify, for team_campaign.
  name: Tiltify Team Campaign API
  slug: tiltify-team-campaign-api
- baseURL: https://v5api.tiltify.com
  baseurl_source: declared
  description: The User API from Tiltify, for user.
  name: Tiltify User API
  slug: tiltify-user-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/tiltify/agentic-access/tiltify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiltify-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tiltify/rules/tiltify-rules.yml
  title: ''
  type: Spectral
  url: rules/tiltify-rules.yml
- group: design
  href: https://artifacts.apis.io/tiltify/json-ld/tiltify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiltify-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiltify/vocabulary/tiltify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiltify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tiltify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tiltify/data-model/tiltify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiltify-data-model.yml
- group: design
  href: https://artifacts.apis.io/tiltify/conventions/tiltify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiltify-conventions.yml
- group: start
  href: https://artifacts.apis.io/tiltify/sandbox/tiltify-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tiltify-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tiltify/authentication/tiltify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiltify-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tiltify/scopes/tiltify-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tiltify-scopes.yml
- group: operate
  href: https://artifacts.apis.io/tiltify/lifecycle/tiltify-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tiltify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tiltify/lifecycle/tiltify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiltify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tiltify/errors/tiltify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiltify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tiltify/conformance/tiltify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiltify-conformance.yml
- group: other
  href: https://artifacts.apis.io/tiltify/overlays/tiltify-cause-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tiltify-cause-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tiltify/hosts/tiltify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiltify-hosts.yml
- group: build
  href: https://artifacts.apis.io/tiltify/integrations/tiltify-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tiltify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tiltify/vendors/tiltify-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tiltify-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tiltify/security/tiltify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiltify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiltify.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tiltify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tiltify.com/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tiltify.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tiltify.com/docs/category/getting-started
- group: operate
  title: ''
  type: Support
  url: https://community.tiltify.com/support
- group: company
  title: ''
  type: Blog
  url: https://blog.tiltify.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tiltify
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiltify.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tiltify.com/
- group: start
  title: ''
  type: Login
  url: https://app.tiltify.com/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/tiltify
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiltify.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiltify.com/pages/privacy-policy
created: '2026-12-23'
description: Tiltify is a fundraising platform "Made for Fundraisers", used by creators, live streamers, teams and causes to run charity campaigns and fundraising events. Its developer platform (developers.tiltify.com) documents the v5 Tiltify public API, split into Public, Private and Cause references, secured with OAuth 2.0 client-credentials and authorization-code flows and scopes, plus webhooks with subscriptions, signature verification, retries and relays for receiving notifications when campaign, team and cause data changes.
image: https://developers.tiltify.com/img/tiltify.png
json_schemas:
- name: AuctionHouse
  property_count: 21
  slug: tiltify-auction-house
- name: Campaign
  property_count: 27
  slug: tiltify-campaign
- name: Cause
  property_count: 15
  slug: tiltify-cause
- name: Donation
  property_count: 18
  slug: tiltify-donation
- name: Fact
  property_count: 28
  slug: tiltify-fact
- name: FundraisingEvent
  property_count: 22
  slug: tiltify-fundraising-event
- name: PaginatedResponse
  property_count: 2
  slug: tiltify-paginated-response
- name: PersonalCampaign
  property_count: 21
  slug: tiltify-personal-campaign
- name: TeamCampaign
  property_count: 26
  slug: tiltify-team-campaign
- name: WebhookEndpoint
  property_count: 8
  slug: tiltify-webhook-endpoint
- name: WebhookRelayKey
  property_count: 8
  slug: tiltify-webhook-relay-key
- name: WebhookSubscription
  property_count: 6
  slug: tiltify-webhook-subscription
jsonld:
- class_count: 93
  name: Tiltify Context
  property_count: 172
  slug: tiltify-context
layout: provider
modified: '2026-12-24'
name: Tiltify
nav: Providers
network: true
overview: 'Tiltify publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Auction House API, Donation API, Legacy Relay API, and 10 more. Tagged areas include Company, Fundraising, Charity, Non-Profit, and Live Streaming.


  The Tiltify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tiltify''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
plans:
- name: Tiltify Plans Pricing
  plan_count: 0
  slug: tiltify-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Tiltify Rate Limits
  slug: tiltify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Tiltify API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 9
  slug: tiltify-rules
scopes:
- name: Tiltify Scopes
  scope_count: 2
  slug: tiltify-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.08
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 76.6
    developer_ergonomics: 64.5
    discoverability: 71.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 30.8
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tiltify Authentication
  slug: tiltify-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tiltify Domain Security
  slug: tiltify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: cause-event-reporting
  slug: tiltify-cause-event-reporting
  url: https://artifacts.apis.io/tiltify/skills/tiltify-cause-event-reporting.md
- name: tiltify-create-and-activate-webhook
  slug: tiltify-create-and-activate-webhook
  url: https://artifacts.apis.io/tiltify/skills/tiltify-create-and-activate-webhook.md
- name: manage-webhook-relay-keys
  slug: tiltify-manage-webhook-relay-keys
  url: https://artifacts.apis.io/tiltify/skills/tiltify-manage-webhook-relay-keys.md
- name: manage-webhook-subscriptions
  slug: tiltify-manage-webhook-subscriptions
  url: https://artifacts.apis.io/tiltify/skills/tiltify-manage-webhook-subscriptions.md
- name: track-campaign-fundraising
  slug: tiltify-track-campaign-fundraising
  url: https://artifacts.apis.io/tiltify/skills/tiltify-track-campaign-fundraising.md
slug: tiltify
tags:
- Company
- Fundraising
- Charity
- Non-Profit
- Live Streaming
- Donations
- Webhook
- OAuth
website: https://tiltify.com
---
