---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: kokofinance-net Agentic Access
  operation_count: 39
  slug: kokofinance-net-agentic-access
  summary_line: 39 operations · 19 acting
api_count: 1
apis:
- description: Stripe billing — checkout sessions and customer portal.
  name: kokofinance-net Billing API
  phrasing_intents:
  - id: create_portal_session_api_v1_platform_billing_portal_post
    intent: Open the billing management portal
    question: How do I let a customer manage their subscription and payment method in the portal?
  phrasing_ops: 1
  slug: kokofinance-net-billing-api
- description: Credit card catalog — browse, search, and get detailed card information with structured fields.
  name: kokofinance-net Cards API
  phrasing_intents:
  - id: list_cards_api_v1_cards__get
    intent: Browse credit cards
    question: Which credit cards are available in the US?
  - id: get_all_changes_api_v1_cards_changes_get
    intent: Get card data changes since a date
    question: What has changed in the card database since last month?
  - id: get_card_detail_api_v1_cards__card_id__get
    intent: Get a card's full details
    question: What rewards, fees and sign-on bonus does a card offer?
  - id: get_card_terms_api_v1_cards__card_id__terms_get
    intent: Read a card's APR and fee terms
    question: What is the purchase APR and penalty APR on a credit card?
  - id: get_card_history_api_v1_cards__card_id__history_get
    intent: Review a card's change history
    question: Has a card's interest rate or fee changed recently?
  - id: search_cards_api_v1_cards_search_post
    intent: Search cards by spending and budget
    question: Which card gives the most points on my dining spending?
  phrasing_ops: 6
  slug: kokofinance-net-cards-api
- description: Developer account management — dashboard, API keys, organization settings.
  name: kokofinance-net Developers API
  phrasing_intents:
  - id: get_dashboard_api_v1_platform_developers_dashboard_get
    intent: Get the developer dashboard
    question: What usage stats and keys does my developer dashboard show?
  - id: developer_setup_api_v1_platform_developers_setup_post
    intent: Set up a developer org and tier
    question: How do I create a new organization and pick a tier?
  - id: create_key_api_v1_platform_developers_keys_post
    intent: Generate a new API key
    question: How do I generate another API key for my organization?
  - id: rotate_key_api_v1_platform_developers_keys__key_prefix__rotate_post
    intent: Rotate an API key
    question: How do I rotate an old API key to get a new one?
  - id: deactivate_key_api_v1_platform_developers_keys__key_prefix__deactivate_post
    intent: Deactivate an API key
    question: How do I stop an API key from working?
  - id: update_organization_api_v1_platform_developers_organization_put
    intent: Rename my organization
    question: How do I change the name of my organization?
  - id: developer_setup_intent_api_v1_platform_developers_billing_setup_intent_post
    intent: Collect a card without charging
    question: How do I save a card for billing without charging it?
  - id: developer_portal_api_v1_platform_developers_billing_portal_post
    intent: Open the billing portal
    question: How do I manage my subscription and payment methods?
  phrasing_ops: 9
  slug: kokofinance-net-developers-api
- description: Computational endpoints — compare cards, get recommendations, calculate value, renewal analysis, merchant optimization.
  name: kokofinance-net Intelligence API
  phrasing_intents:
  - id: compare_cards_api_v1_intelligence_compare_post
    intent: Compare credit cards side by side
    question: How do I compare two credit cards side by side?
  - id: recommend_cards_api_v1_intelligence_recommend_post
    intent: Recommend cards for a spending category
    question: Which card earns the most rewards for dining?
  - id: calculate_card_value_api_v1_intelligence_value_post
    intent: Calculate a card's financial value
    question: What is the net value of a card with a given fee and spending?
  - id: renewal_check_api_v1_intelligence_renewal_post
    intent: Check if a card is worth renewing
    question: Should I renew my card or cancel it?
  - id: merchant_best_card_api_v1_intelligence_merchant_best_card_post
    intent: Find the best card for a merchant
    question: Which card earns the most on a purchase at a specific merchant?
  - id: merchant_benefits_api_v1_intelligence_merchant_benefits_post
    intent: Check card benefits at a merchant
    question: Does any of my cards have a credit at a merchant?
  phrasing_ops: 6
  slug: kokofinance-net-intelligence-api
- description: The International API from kokofinance-net — 4 operation(s) for international.
  name: kokofinance-net International API
  phrasing_intents:
  - id: market_list_cards_api_v1__country__cards__get
    intent: List credit cards available in a country
    question: Which credit cards can I get in the UK?
  - id: market_get_card_detail_api_v1__country__cards__card_id__get
    intent: Get a credit card's full details
    question: What does a specific card offer, like its rewards and fees?
  - id: market_search_cards_api_v1__country__cards_search_post
    intent: Search credit cards in a country
    question: How do I find cards that match my spending habits?
  - id: market_compare_cards_api_v1__country__cards_compare_post
    intent: Compare credit cards side by side
    question: Which card is best for travel rewards compared to cash back?
  phrasing_ops: 4
  slug: kokofinance-net-international-api
- description: System health, API status, and usage tracking.
  name: kokofinance-net Platform API
  phrasing_intents:
  - id: v1_health_api_v1_platform_health_get
    intent: Check the platform's health
    question: Is the Koko Finance API up right now?
  - id: v1_status_api_v1_platform_status_get
    intent: Check API status and rate limits
    question: Which endpoints does the API currently support?
  - id: get_usage_api_v1_platform_usage_get
    intent: Check current API usage
    question: How much of my billing period's API usage have I used up?
  phrasing_ops: 3
  slug: kokofinance-net-platform-api
- description: User portfolio management — analyze your cards, manage point balances, get redemption strategies.
  name: kokofinance-net Portfolio API
  phrasing_intents:
  - id: v1_analyze_portfolio_api_v1_portfolio_analyze_post
    intent: Analyze a credit card portfolio
    question: Which cards in my portfolio are worth keeping?
  - id: v1_points_playbook_api_v1_portfolio_points_playbook_post
    intent: Generate points redemption strategies
    question: How should I redeem my points to maximize cashback?
  - id: get_balances_api_v1_portfolio_points_balances_get
    intent: Get stored point balances
    question: What are my current point balances?
  - id: save_balances_api_v1_portfolio_points_balances_post
    intent: Save point balances
    question: How do I store my point balances?
  - id: delete_balance_api_v1_portfolio_points_balances__program_key__delete
    intent: Delete a point balance entry
    question: How do I remove a single program's balance?
  - id: get_summary_api_v1_portfolio_points_summary_get
    intent: Get total points value
    question: What is my total points value across all programs?
  phrasing_ops: 6
  slug: kokofinance-net-portfolio-api
- description: Static reference data — points programs, benefit categories, program valuations.
  name: kokofinance-net Reference API
  phrasing_intents:
  - id: list_programs_api_v1_reference_programs_get
    intent: List verified points programs
    question: Which points programs are verified and active?
  - id: get_program_api_v1_reference_programs__program_key__get
    intent: Get a points program's details
    question: What transfer partners does a points program accept?
  - id: get_program_history_api_v1_reference_programs__program_key__history_get
    intent: Get a program's valuation history
    question: How has a program's CPP changed over time?
  - id: v1_benefit_categories_api_v1_reference_benefit_categories_get
    intent: List benefit categories and keys
    question: What benefit keys can I use when selecting a card?
  phrasing_ops: 4
  slug: kokofinance-net-reference-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/kokofinance-net/capabilities/kokofinance-net-capability-edges.yml
  title: kokofinance-net Business Capability Map
  type: CapabilityMap
  url: capabilities/kokofinance-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kokofinance-net/agentic-access/kokofinance-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kokofinance-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kokofinance-net/rate-limits/kokofinance-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kokofinance-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kokofinance-net/plans/kokofinance-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kokofinance-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kokofinance-net/rules/kokofinance-net-rules.yml
  title: ''
  type: Spectral
  url: rules/kokofinance-net-rules.yml
- group: design
  href: https://artifacts.apis.io/kokofinance-net/json-ld/kokofinance-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kokofinance-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/kokofinance-net/vocabulary/kokofinance-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kokofinance-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kokofinance-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kokofinance-net/data-model/kokofinance-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kokofinance-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/kokofinance-net/conventions/kokofinance-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kokofinance-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/kokofinance-net/lifecycle/kokofinance-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kokofinance-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kokofinance-net/errors/kokofinance-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kokofinance-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kokofinance-net/conformance/kokofinance-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kokofinance-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kokofinance-net/well-known/kokofinance-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kokofinance-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/kokofinance-net/hosts/kokofinance-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kokofinance-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/kokofinance-net/packages/kokofinance-net-packages.yml
  title: ''
  type: SDKs
  url: packages/kokofinance-net-packages.yml
- group: build
  href: https://artifacts.apis.io/kokofinance-net/packages/kokofinance-net-packages.yml
  title: ''
  type: Packages
  url: packages/kokofinance-net-packages.yml
- group: auth
  href: https://artifacts.apis.io/kokofinance-net/authentication/kokofinance-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kokofinance-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kokofinance-net/security/kokofinance-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kokofinance-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kokofinance.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kokofinance.net/dashboard.html
- group: docs
  title: ''
  type: Documentation
  url: https://kokofinance.net/developers.html
- group: docs
  title: ''
  type: APIReference
  url: https://kokofinance.net/docs/rest-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://kokofinance.net/developers.html
- group: operate
  title: ''
  type: Support
  url: https://kokofinance.net/contact.html
- group: commercial
  title: ''
  type: Pricing
  url: https://kokofinance.net/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://kokofinance.net/dashboard.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kokofinance.net/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kokofinance.net/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KokoFinance
- group: commercial
  href: https://artifacts.apis.io/kokofinance-net/terms/kokofinance-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kokofinance-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kokofinance-net/privacy/kokofinance-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kokofinance-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kokofinance-net/eligibility/kokofinance-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kokofinance-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kokofinance-net/ai-preferences/kokofinance-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kokofinance-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kokofinance-net/data-license/kokofinance-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kokofinance-net-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kokofinance/koko-credit-card-plugin
created: '2026-10-30'
description: Koko Finance provides a credit card intelligence platform offering portfolio analysis, recommendations, renewal value assessment, merchant-level advice, and detailed card term extraction (APR, penalties) with change tracking over time. The service is available via a REST API and an MCP server, with tiered evaluation options and the ability to ship card intelligence in a day.
finops:
- has_sources: true
  method: derived
  name: kokofinance-net Finops
  primary_unit: ''
  service_category: ''
  slug: kokofinance-net-finops
  template: true
image: https://kokofinance.net/images/koko-og-image.png
json_schemas:
- name: CreateKeyRequest
  property_count: 2
  slug: kokofinance-net-create-key-request
- name: SetupRequest
  property_count: 3
  slug: kokofinance-net-setup-request
- name: UpdateOrgRequest
  property_count: 1
  slug: kokofinance-net-update-org-request
- name: V1CardSearchRequest
  property_count: 6
  slug: kokofinance-net-v1-card-search-request
- name: V1CardValueRequest
  property_count: 7
  slug: kokofinance-net-v1-card-value-request
- name: V1PlaybookRequest
  property_count: 3
  slug: kokofinance-net-v1-playbook-request
- name: V1PortfolioAnalyzeRequest
  property_count: 3
  slug: kokofinance-net-v1-portfolio-analyze-request
- name: V1RecommendRequest
  property_count: 4
  slug: kokofinance-net-v1-recommend-request
- name: V1RenewalCheckRequest
  property_count: 7
  slug: kokofinance-net-v1-renewal-check-request
jsonld:
- class_count: 41
  name: Kokofinance Net Context
  property_count: 102
  slug: kokofinance-net-context
layout: provider
modified: '2026-10-30'
name: kokofinance-net
nav: Providers
network: true
overview: 'kokofinance-net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Billing API, Cards API, Developers API, and 5 more. Tagged areas include Company, Fintech, Credit Cards, and MCP.


  The kokofinance-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kokofinance-net''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: kokofinance-net Plans Pricing
  plan_count: 3
  slug: kokofinance-net-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: kokofinance-net Rate Limits
  slug: kokofinance-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: kokofinance-net API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: kokofinance-net-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.81
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 62.2
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/kokofinance-net/kokofinance-net-2026-11-03T134504.png
security:
- kind: authentication
  name: kokofinance-net Authentication
  slug: kokofinance-net-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: kokofinance-net Domain Security
  slug: kokofinance-net-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: kokofinance-net-intelligence
  slug: kokofinance-net-intelligence
  url: https://artifacts.apis.io/kokofinance-net/skills/kokofinance-net-intelligence.md
slug: kokofinance-net
tags:
- Company
- Fintech
- Credit Cards
- MCP
website: https://kokofinance.net/
---
