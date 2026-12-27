---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Perx Technologies Agentic Access
  operation_count: 94
  slug: perx-agentic-access
  summary_line: 94 operations · 44 acting
api_count: 2
apis:
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The App Triggers API enables you to send events outside of Perx, such as an action completed on a mobile app, an updated status from a backend system, etc). You can also use this trigger to set up add
  name: Perx Technologies App Triggers API
  slug: perx-app-triggers-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: 'Perx uses OAuth 2.0 to authenticate API calls between an application and any of the Perx’s API endpoints. There are 2 levels of authentication in Perx: Application Authentication (for Backend Systems)'
  name: Perx Technologies Authentication API
  slug: perx-authentication-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Badge API enables you to retrieve a list of badges that can be earned or has been earned by the user. These are straight forward list of achievements that the user can complete.
  name: Perx Technologies Badges API
  slug: perx-badges-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Campaigns API allows you to retrieve and display a list of available Campaigns for a User. You can also use this API to retrieve details of specific Campaigns that have been set up. Additional API
  name: Perx Technologies Campaigns API
  slug: perx-campaigns-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: These APIs cover use of the Cashback Module by the Microsite or Frontend Application. To use these APIs, you must have access to the Cashback Module and defined one or more API triggered Cashback Rule
  name: Perx Technologies Cashback API
  slug: perx-cashback-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: Catalogs are objects created within Perx that may contain a list of one or more Rewards. You can create catalogs on the Perx dashboard to organise rewards into different groups for a better user exper
  name: Perx Technologies Catalogs API
  slug: perx-catalogs-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: Customers refer to the people who buy your goods or subscribe to your services. These are the people to whom you offer your Rewards, Catalogs, Campaigns, and Loyalty Program. Customers return specific
  name: Perx Technologies Customers API
  slug: perx-customers-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Campaigns API allows you to retrieve and display a list of available Campaigns for a User. Before making any requests to the Campaigns endpoint, ensure that you have set up some Campaigns on the D
  name: Perx Technologies Customised APIs / Campaigns API
  slug: perx-customised-apis-campaigns-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Customised APIs / Customer List API from Perx Technologies, for customised apis / customer list.
  name: Perx Technologies Customised APIs / Customer List API
  slug: perx-customised-apis-customer-list-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Customised APIs / Technical Reversal API from Perx Technologies, for customised apis / technical reversal.
  name: Perx Technologies Customised APIs / Technical Reversal API
  slug: perx-customised-apis-technical-reversal-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Customised APIs / Transactions Status (Inquiry) API from Perx Technologies, for customised apis / transactions status (inquiry).
  name: Perx Technologies Customised APIs / Transactions Status (Inquiry) API
  slug: perx-customised-apis-transactions-status-inquiry-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: 'This section includes the following examples: Get a list of Vouchers with Pagination, sorted by those expiring earliest to latest Get a list of all Redeemed and Expired Vouchers'
  name: Perx Technologies Examples / Vouchers API
  slug: perx-examples-vouchers-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: 'The Games API allows you to retrieve and display the specifics of a Game Campaign that has been set up on the Dashboard. Perx generally handles the rendering and interaction of Game Campaigns (either '
  name: Perx Technologies Game Campaigns API
  slug: perx-game-campaigns-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: To make further API tests and requests, you must create a user account.
  name: Perx Technologies Getting Started / Create a test user account API
  slug: perx-getting-started-create-a-test-user-account-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: 'To verify that your credentials are working properly, make a test application-level authentication where: Variable Description {{host}} your environment. E.g.: https://{{client}}-api.perxtech.io {{cli'
  name: Perx Technologies Getting Started / Make a test API request API
  slug: perx-getting-started-make-a-test-api-request-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: Now that you’ve set up a loyalty program, reward, or campaign on the Perx Platform, you can connect to one of these endpoints to verify the details, access, and eligibility of your test User. Complete
  name: Perx Technologies Getting Started / Test user-level requests API
  slug: perx-getting-started-test-user-level-requests-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Leaderboard API enables you to retrieve a list of leaderboards for rank-based incentives. Leaderboards is a time-based reward system that will give out outcomes once they end. Each rank uniquely h
  name: Perx Technologies Leaderboards API
  slug: perx-leaderboards-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Loyalty APIs allows you to retrieve and display a list of Loyalty Programs for which a User is enrolled. It also retrieves details of the membership tiers and point balances. Before making any req
  name: Perx Technologies Loyalty API
  slug: perx-loyalty-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: Merchants are objects created within Perx that are typically associated with Rewards. Merchants in Perx may have data, such as associated images and branch location information. The Merchants API enab
  name: Perx Technologies Merchants API
  slug: perx-merchants-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The POS / Backend APIs / Cashback API from Perx Technologies, for pos / backend apis / cashback.
  name: Perx Technologies POS / Backend APIs / Cashback API
  slug: perx-pos-backend-apis-cashback-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: Transactions are data points in Perx related to financial transactions. They can be used to represent anything involving a crediting or debiting of currency such as credit card spend, payments or acco
  name: Perx Technologies POS / Backend APIs / Transactions API
  slug: perx-pos-backend-apis-transactions-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Progress Campaign API from Perx Technologies, for progress campaign.
  name: Perx Technologies Progress Campaign API
  slug: perx-progress-campaign-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Quest Campaign API from Perx Technologies, for quest campaign.
  name: Perx Technologies Quest Campaign API
  slug: perx-quest-campaign-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Quiz Campaign API from Perx Technologies, for quiz campaign.
  name: Perx Technologies Quiz Campaign API
  slug: perx-quiz-campaign-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Raffle Campaign / Ticket Transaction API from Perx Technologies, for raffle campaign / ticket transaction.
  name: Perx Technologies Raffle Campaign / Ticket Transaction API
  slug: perx-raffle-campaign-ticket-transaction-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Raffle Campaign / Winning Ticket API from Perx Technologies, for raffle campaign / winning ticket.
  name: Perx Technologies Raffle Campaign / Winning Ticket API
  slug: perx-raffle-campaign-winning-ticket-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Referral API allows you to send a referral to Perx, enabling the system to issue any Rewards that may be associated to the Referral Campaign based on the campaign setup on the Dashboard . If you’r
  name: Perx Technologies Referral Campaigns API
  slug: perx-referral-campaigns-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Rewards API allows you to retrieve and display a list of available Rewards for a User, as well as retrieve details of specific Rewards. Additionally, APIs are available to Reserve, Gift, Favorite,
  name: Perx Technologies Rewards API
  slug: perx-rewards-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Settings API from Perx Technologies, for settings.
  name: Perx Technologies Settings API
  slug: perx-settings-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: 'The Stamps API allows you to retrieve and display the specifics of a Stamp Campaign that have been set up on the Dashboard . You may choose to use Perx’s stamp page templates to display the campaign, '
  name: Perx Technologies Stamp Campaigns API
  slug: perx-stamp-campaigns-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Team Campaign API from Perx Technologies, for team campaign.
  name: Perx Technologies Team Campaign API
  slug: perx-team-campaign-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: Transactions are data points in Perx related to financial transactions. They can be used to represent anything involving a crediting or debiting of currency such as credit card spend, payments or acco
  name: Perx Technologies Transactions API
  slug: perx-transactions-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The User Account API allows you to manage the creation and update of User accounts and attributes within Perx. It also enables you to display the core User information on the frontend website or mobil
  name: Perx Technologies User Accounts API
  slug: perx-user-accounts-api
- baseURL: https://api.perxtech.net
  baseurl_source: declared
  description: The Vouchers API allows you to retrieve and display a list of available Vouchers that have been issued to a User, as well as retrieve the Reward details based on the specific Voucher. Additionally, AP
  name: Perx Technologies Vouchers API
  slug: perx-vouchers-api
artifact_total: 46
common:
- group: agent
  href: https://artifacts.apis.io/perx/agentic-access/perx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perx-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/perx/rules/perx-rules.yml
  title: ''
  type: Spectral
  url: rules/perx-rules.yml
- group: design
  href: https://artifacts.apis.io/perx/vocabulary/perx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/perx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/perx/conventions/perx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perx-conventions.yml
- group: start
  href: https://artifacts.apis.io/perx/sandbox/perx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/perx-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/perx/authentication/perx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perx-authentication.yml
- group: operate
  href: https://artifacts.apis.io/perx/lifecycle/perx-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/perx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/perx/lifecycle/perx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/perx/errors/perx-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/perx-error-codes.yml
- group: design
  href: https://artifacts.apis.io/perx/errors/perx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perx/conformance/perx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perx-conformance.yml
- group: other
  href: https://artifacts.apis.io/perx/overlays/perx-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/perx-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/perx/llms/perx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perx-llms.txt
- group: agent
  href: https://artifacts.apis.io/perx/well-known/perx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perx-well-known.yml
- group: other
  href: https://artifacts.apis.io/perx/hosts/perx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perx-hosts.yml
- group: build
  href: https://artifacts.apis.io/perx/integrations/perx-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/perx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/perx/vendors/perx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perx/security/perx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perxtech.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.perxtech.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.perxtech.com/
- group: operate
  title: ''
  type: Support
  url: https://support.perxtech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.perxtech.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.perxtech.com/in-the-news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perxtech
- group: operate
  title: ''
  type: Contact
  url: https://www.perxtech.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perxtech.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perxtech.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perx/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/perxenterprise
created: '2026-12-18'
description: Perx Technologies is a Singapore-based company that offers a behavioural loyalty and customer engagement platform built for banks, insurers and fintechs, covering rewards, gamified milestone quests, campaigns and referral programmes that drive onboarding, activation and retention. Developers integrate mobile apps and backend systems with Perx core modules through RESTful APIs published as Postman documentation on its developer portal.
image: https://www.perxtech.com/wp-content/uploads/2023/08/HomePage-PLG-OG-1.png
layout: provider
modified: '2026-12-23'
name: Perx Technologies
nav: Providers
network: true
overview: 'Perx Technologies publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including App Triggers API, Authentication API, Badges API, and 31 more. Tagged areas include Company, Loyalty, Customer Engagement, Rewards, and Gamification.


  The Perx Technologies catalog on APIs.io includes 1 Spectral governance ruleset.


  Perx Technologies'' developer surface includes sandbox, authentication, API reference, support, engineering blog, and 26 more developer resources.'
plans:
- name: Perx Technologies Plans Pricing
  plan_count: 0
  slug: perx-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Perx Technologies Rate Limits
  slug: perx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Perx Technologies API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 8
  slug: perx-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.91
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 14.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 34
      marker_coverage: 100.0
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Perx Technologies Authentication
  slug: perx-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Perx Technologies Domain Security
  slug: perx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: perx-cashback-issue-and-view
  slug: perx-cashback-issue-and-view
  url: https://artifacts.apis.io/perx/skills/perx-cashback-issue-and-view.md
- name: perx-loyalty-points
  slug: perx-loyalty-points
  url: https://artifacts.apis.io/perx/skills/perx-loyalty-points.md
- name: perx-merchants-favorite-flow
  slug: perx-merchants-favorite-flow
  url: https://artifacts.apis.io/perx/skills/perx-merchants-favorite-flow.md
- name: perx-play-game-campaign
  slug: perx-play-game-campaign
  url: https://artifacts.apis.io/perx/skills/perx-play-game-campaign.md
- name: perx-redeem-reward
  slug: perx-redeem-reward
  url: https://artifacts.apis.io/perx/skills/perx-redeem-reward.md
- name: perx-redeem-voucher
  slug: perx-redeem-voucher
  url: https://artifacts.apis.io/perx/skills/perx-redeem-voucher.md
slug: perx
tags:
- Company
- Loyalty
- Customer Engagement
- Rewards
- Gamification
- Banking
- Fintech
- Insurance
website: https://www.perxtech.com/
---
