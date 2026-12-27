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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for AskMiles AI services
  name: AskMiles AI API
  slug: askmiles-ai-api-2
- baseURL: https://api.askmiles.ai
  baseurl_source: declared
  conformant_ops: 5
  description: 'AskMiles AI API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: AskMiles AI API
  slug: askmiles-ai-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/askmiles-ai/plans/askmiles-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askmiles-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/askmiles-ai/rules/askmiles-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/askmiles-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/askmiles-ai/json-ld/askmiles-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/askmiles-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/askmiles-ai/vocabulary/askmiles-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/askmiles-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/askmiles-ai/data-model/askmiles-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askmiles-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/askmiles-ai/authentication/askmiles-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askmiles-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/askmiles-ai/errors/askmiles-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/askmiles-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/askmiles-ai/conformance/askmiles-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askmiles-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/askmiles-ai/llms/askmiles-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askmiles-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/askmiles-ai/well-known/askmiles-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/askmiles-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/askmiles-ai/well-known/askmiles-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askmiles-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/askmiles-ai/hosts/askmiles-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askmiles-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/askmiles-ai/vendors/askmiles-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askmiles-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://askmiles.ai/security
- group: start
  title: ''
  type: Login
  url: https://askmiles.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://askmiles.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://askmiles.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://askmiles.ai/blog
- group: auth
  href: https://artifacts.apis.io/askmiles-ai/security/askmiles-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/askmiles-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/askmiles-ai/security/askmiles-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askmiles-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askmiles.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://askmiles.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://askmiles.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://askmiles.ai/docs/getting-started/personal-key
- group: operate
  title: ''
  type: Support
  url: https://askmiles.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://askmiles.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askmiles.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askmiles.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/askmiles-ai/terms/askmiles-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askmiles-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askmiles-ai/privacy/askmiles-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askmiles-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askmiles-ai/eligibility/askmiles-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askmiles-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askmiles-ai/ai-preferences/askmiles-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askmiles-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askmiles-ai/data-license/askmiles-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askmiles-ai-data-license.yml
created: '2026-11-01'
description: AskMiles AI is an independent credit‑card rewards assistant that helps users decide which credit cards to use, keep, or acquire next. The platform provides personalized recommendations, calculates point values, and offers insights on card benefits without requiring users to create an account. It features tools for card comparison, reward optimization, and transfer strategies, aiming to maximize the value of existing and potential credit‑card rewards.
image: https://askmiles.ai/og-image-v4.png
json_schemas:
- name: GetPublicCreditCardsResponse
  property_count: 18
  slug: askmiles-ai-get-public-credit-cards-response
- name: GetPublicValuationsResponse
  property_count: 6
  slug: askmiles-ai-get-public-valuations-response
- name: GetV1PublicBenefitsSearchResponse
  property_count: 6
  slug: askmiles-ai-get-v1-public-benefits-search-response
- name: GetV1PublicCreditCardsResponse
  property_count: 18
  slug: askmiles-ai-get-v1-public-credit-cards-response
- name: PostRegisterRequest
  property_count: 6
  slug: askmiles-ai-post-register-request
- name: PostWellKnownOauthAuthorizationServerRequest
  property_count: 6
  slug: askmiles-ai-post-well-known-oauth-authorization-server-request
jsonld:
- class_count: 31
  name: Askmiles Ai Context
  property_count: 57
  slug: askmiles-ai-context
layout: provider
modified: '2026-11-01'
name: AskMiles AI
nav: Providers
network: true
overview: 'AskMiles AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Credit Cards, Rewards, Personal Finance, and Artificial Intelligence.


  The AskMiles AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AskMiles AI''s developer surface includes authentication, changelog, engineering blog, documentation, API reference, getting-started guide, support, and 26 more developer resources.'
plans:
- name: AskMiles AI Plans Pricing
  plan_count: 2
  slug: askmiles-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AskMiles AI API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: askmiles-ai-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 19.5
      score: 26.5
      weight: 0.15
    base: 45.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.29
  coverage:
    artifact_dirs: 29
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askmiles-ai/askmiles-ai-2026-12-08T193001.png
security:
- kind: authentication
  name: AskMiles AI Authentication
  slug: askmiles-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AskMiles AI Domain Security
  slug: askmiles-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AskMiles AI Vulnerability Disclosure
  slug: askmiles-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: askmiles-ai
tags:
- Fintech
- Credit Cards
- Rewards
- Personal Finance
- Artificial Intelligence
website: https://askmiles.ai/
---
