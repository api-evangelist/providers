---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Patreon Agentic Access
  operation_count: 16
  slug: patreon-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- description: 'The Patreon REST API v2 follows the JSON:API specification. It exposes campaigns, members (patrons), posts, tiers, benefits, addresses, and webhooks. Authentication uses OAuth 2.0 with creator-issued '
  name: Patreon API v2
  slug: patreon-api-v2
- baseURL: https://www.patreon.com/api/oauth2/v2
  baseurl_source: declared
  description: The Oauth2 API from Patreon — 13 operation(s) for oauth2.
  name: Patreon Oauth2 API
  phrasing_intents:
  - id: getOauth2Authorize
    intent: Start the OAuth2 authorization flow
    question: How do I get a user's Patreon account linked to my app?
  - id: postApiOauth2Token
    intent: Exchange an OAuth code for an access token
    question: How do I turn an OAuth authorization code into an access token?
  - id: getApiOauth2V2Identity
    intent: Get the current user's profile
    question: Which Patreon account is my access token signed in to?
  - id: getApiOauth2V2Campaigns
    intent: List my Patreon campaigns
    question: What Patreon campaigns do I own?
  - id: getApiOauth2V2CampaignsByCampaignId
    intent: Get one Patreon campaign
    question: How do I look up a single campaign by its ID?
  - id: getApiOauth2V2CampaignsByCampaignIdMembers
    intent: List members of a campaign
    question: Who are the members of a Patreon campaign?
  - id: getApiOauth2V2MembersByMemberId
    intent: Get one Patreon member
    question: How do I look up a single patron by ID?
  - id: getApiOauth2V2CampaignsByCampaignIdPosts
    intent: List posts on a campaign
    question: What posts have been published on a Patreon campaign?
  phrasing_ops: 16
  slug: patreon-oauth2-api
artifact_total: 12
collections:
- collection_type: open
  name: Patreon API v2 Oauth2 API
  slug: open-patreon-oauth2-api
- collection_type: open
  name: Patreon API v2
  slug: open-patreon
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.patreon.com/
- group: design
  href: https://artifacts.apis.io/patreon/rules/patreon-rules.yml
  title: ''
  type: Spectral
  url: rules/patreon-rules.yml
- group: design
  href: https://artifacts.apis.io/patreon/vocabulary/patreon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patreon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/patreon/conformance/patreon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patreon-conformance.yml
- group: other
  href: https://artifacts.apis.io/patreon/overlays/patreon-oauth2-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/patreon-oauth2-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/patreon/well-known/patreon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patreon-security.txt
- group: auth
  href: https://artifacts.apis.io/patreon/well-known/patreon-patreon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patreon-patreon-security.txt
- group: agent
  href: https://artifacts.apis.io/patreon/well-known/patreon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patreon-well-known.yml
- group: other
  href: https://artifacts.apis.io/patreon/hosts/patreon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patreon-hosts.yml
- group: build
  href: https://artifacts.apis.io/patreon/integrations/patreon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/patreon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/patreon/vendors/patreon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patreon-vendors.yml
- group: build
  href: https://artifacts.apis.io/patreon/packages/patreon-packages.yml
  title: ''
  type: SDKs
  url: packages/patreon-packages.yml
- group: build
  href: https://artifacts.apis.io/patreon/packages/patreon-packages.yml
  title: ''
  type: Packages
  url: packages/patreon-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.patreon.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.patreon.com/
- group: auth
  title: ''
  type: Security
  url: https://www.patreon.com/policy/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.patreon.com/press
- group: start
  title: ''
  type: Login
  url: https://www.patreon.com/login
- group: other
  href: https://artifacts.apis.io/patreon/capabilities/patreon-capability-edges.yml
  title: Patreon Business Capability Map
  type: CapabilityMap
  url: capabilities/patreon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/patreon/agentic-access/patreon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patreon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/patreon/security/patreon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patreon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patreon/security/patreon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patreon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/patreon/authentication/patreon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patreon-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Patreon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/patreon
- group: company
  title: ''
  type: Website
  url: https://www.patreon.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.patreon.com/
- group: start
  title: ''
  type: Signup
  url: https://www.patreon.com/portal/registration/register-clients
- group: operate
  title: ''
  type: Forums
  url: https://www.patreondevelopers.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.patreon.com/pricing
- group: commercial
  href: https://artifacts.apis.io/patreon/plans/patreon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patreon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/patreon/rate-limits/patreon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/patreon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/patreon/finops/patreon-finops.yml
  title: ''
  type: FinOps
  url: finops/patreon-finops.yml
created: '2026-05-08'
description: Patreon is a membership platform that enables creators to build sustainable income through tiered subscriptions, exclusive content publishing, community engagement, and integrated payment processing. The service supports a wide range of creator types, from video producers and podcasters to writers and visual artists, offering tools for direct fan interaction, merchandise sales, and patron management. The Patreon API v2 follows the JSON:API specification and exposes campaigns, members, posts, tiers, benefits, and webhooks via OAuth 2.0, allowing developers to integrate Patreon functionality into their own applications and services.
finops:
- has_sources: true
  method: generated
  name: Patreon Finops
  primary_unit: ''
  service_category: Creator Economy
  slug: patreon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/patreon.png
layout: provider
modified: '2026-05-08'
name: Patreon
nav: Providers
network: true
overview: 'Patreon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Oauth2 API, and 1 more. Tagged areas include Creator Economy, Membership, Subscription, Content, and Community.


  The Patreon catalog on APIs.io includes 1 Spectral governance ruleset.


  Patreon''s developer surface includes support, authentication, developer portal, signup flow, pricing, and 28 more developer resources.'
plans:
- name: Patreon Plans Pricing
  plan_count: 1
  slug: patreon-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Patreon Rate Limits
  slug: patreon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Patreon API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: patreon-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 15.1
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.37
  coverage:
    artifact_dirs: 25
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 47.1
    developer_ergonomics: 36.0
    discoverability: 78.6
    operational_transparency: 39.3
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/patreon/patreon-2026-06-20T191442.png
security:
- kind: authentication
  name: Patreon Authentication
  slug: patreon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Patreon Domain Security
  slug: patreon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Patreon Vulnerability Disclosure
  slug: patreon-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: patreon
tags:
- Creator Economy
- Membership
- Subscription
- Content
- Community
website: https://www.patreon.com/
---
