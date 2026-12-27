---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.backerkit.com/
- group: operate
  title: ''
  type: Support
  url: https://help.backerkit.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.backerkit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.backerkit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.backerkit.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.backerkit.com/c/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.backerkit.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backerkit.com/privacy_policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/backerkit
- group: operate
  title: ''
  type: StatusPage
  url: https://status.backerkit.com
- group: auth
  href: https://artifacts.apis.io/backerkit/security/backerkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backerkit-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/backerkit/terms/backerkit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backerkit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backerkit/privacy/backerkit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backerkit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backerkit/eligibility/backerkit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backerkit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/backerkit/ai-preferences/backerkit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/backerkit-ai-preferences.yml
created: '2026-07-17'
description: BackerKit is a crowdfunding and pledge-management platform for professional creators. It began as backer-survey and data-management software that helps creators who funded projects on Kickstarter and Indiegogo collect shipping addresses, sell add-ons and pre-orders, charge cards, and manage backer data for reward fulfillment. It has since grown into a full crowdfunding platform of its own, powering campaigns end to end and, in 2024, roughly one in every four dollars raised on Kickstarter. BackerKit is a Y Combinator company. It exposes integration API keys (API key, secret, and Store GUID) so creators can connect fulfillment services such as ShipStation, but it does not publish a public, self-serve developer API, OpenAPI definition, or SDKs; developer access is account-scoped and configured inside the BackerKit dashboard.
image: https://avatars.githubusercontent.com/backerkit
layout: provider
modified: '2026-07-18'
name: Backerkit
nav: Providers
network: true
overview: 'Backerkit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crowdfunding, Pledge Management, Fulfillment, and Creator Economy.


  Backerkit''s developer surface includes support, pricing, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backerkit/backerkit-2026-07-25T202219.png
security:
- kind: domain-security
  name: Backerkit Domain Security
  slug: backerkit-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: backerkit
tags:
- Company
- Crowdfunding
- Pledge Management
- Fulfillment
- Creator Economy
- Payments
- E-Commerce
- Y Combinator
website: https://www.backerkit.com/
---
