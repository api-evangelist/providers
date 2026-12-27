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
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Reverb Agentic Access
  operation_count: 49
  slug: reverb-agentic-access
  summary_line: 49 operations · 4 acting
api_count: 1
apis:
- description: HATEOAS hypermedia REST API at https://reverb.com/api using application/hal+json. Auth via POST /api/auth/tokens to obtain a token used in X-Auth-Token header. Endpoints exposed via _links include acc
  name: Reverb REST API
  slug: rest-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Accounts API from Reverb — 1 operation(s) for accounts.
  name: Reverb Accounts API
  slug: reverb-accounts-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Articles API from Reverb — 2 operation(s) for articles.
  name: Reverb Articles API
  slug: reverb-articles-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Auth API from Reverb — 4 operation(s) for auth.
  name: Reverb Auth API
  slug: reverb-auth-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Autocomplete API from Reverb — 1 operation(s) for autocomplete.
  name: Reverb Autocomplete API
  slug: reverb-autocomplete-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Autosuggest API from Reverb — 1 operation(s) for autosuggest.
  name: Reverb Autosuggest API
  slug: reverb-autosuggest-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Braintree API from Reverb — 1 operation(s) for braintree.
  name: Reverb Braintree API
  slug: reverb-braintree-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Cart API from Reverb — 1 operation(s) for cart.
  name: Reverb Cart API
  slug: reverb-cart-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Categories API from Reverb — 2 operation(s) for categories.
  name: Reverb Categories API
  slug: reverb-categories-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Collections API from Reverb — 1 operation(s) for collections.
  name: Reverb Collections API
  slug: reverb-collections-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Countries API from Reverb — 1 operation(s) for countries.
  name: Reverb Countries API
  slug: reverb-countries-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Currencies API from Reverb — 2 operation(s) for currencies.
  name: Reverb Currencies API
  slug: reverb-currencies-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Listings API from Reverb — 1 operation(s) for listings.
  name: Reverb Listings API
  slug: reverb-listings-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The My API from Reverb — 21 operation(s) for my.
  name: Reverb My API
  slug: reverb-my-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Payment Methods API from Reverb — 1 operation(s) for payment methods.
  name: Reverb Payment Methods API
  slug: reverb-payment-methods-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Priceguide API from Reverb — 1 operation(s) for priceguide.
  name: Reverb Priceguide API
  slug: reverb-priceguide-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Push Notifications API from Reverb — 1 operation(s) for push notifications.
  name: Reverb Push Notifications API
  slug: reverb-push-notifications-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Reverb API API from Reverb — 1 operation(s) for reverb api.
  name: Reverb API
  slug: reverb-reverb-api-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Shipping API from Reverb — 2 operation(s) for shipping.
  name: Reverb Shipping API
  slug: reverb-shipping-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Shop API from Reverb — 3 operation(s) for shop.
  name: Reverb Shop API
  slug: reverb-shop-api
- baseURL: https://reverb.com/api
  baseurl_source: declared
  description: The Wants API from Reverb — 1 operation(s) for wants.
  name: Reverb Wants API
  slug: reverb-wants-api
artifact_total: 50
collections:
- collection_type: open
  name: Reverb Accounts API
  slug: open-reverb-accounts-api
- collection_type: open
  name: Reverb Accounts Articles API
  slug: open-reverb-articles-api
- collection_type: open
  name: Reverb Accounts Auth API
  slug: open-reverb-auth-api
- collection_type: open
  name: Reverb Accounts Autocomplete API
  slug: open-reverb-autocomplete-api
- collection_type: open
  name: Reverb Accounts Autosuggest API
  slug: open-reverb-autosuggest-api
- collection_type: open
  name: Reverb Accounts Braintree API
  slug: open-reverb-braintree-api
- collection_type: open
  name: Reverb Accounts Cart API
  slug: open-reverb-cart-api
- collection_type: open
  name: Reverb Accounts Categories API
  slug: open-reverb-categories-api
- collection_type: open
  name: Reverb Accounts Collections API
  slug: open-reverb-collections-api
- collection_type: open
  name: Reverb Accounts Countries API
  slug: open-reverb-countries-api
- collection_type: open
  name: Reverb Accounts Currencies API
  slug: open-reverb-currencies-api
- collection_type: open
  name: Reverb Accounts Listings API
  slug: open-reverb-listings-api
- collection_type: open
  name: Reverb Accounts My API
  slug: open-reverb-my-api
- collection_type: open
  name: Reverb Accounts Payment Methods API
  slug: open-reverb-payment-methods-api
- collection_type: open
  name: Reverb Accounts Priceguide API
  slug: open-reverb-priceguide-api
- collection_type: open
  name: Reverb Accounts Push Notifications API
  slug: open-reverb-push-notifications-api
- collection_type: open
  name: Reverb Accounts Reverb API API
  slug: open-reverb-reverb-api-api
- collection_type: open
  name: Reverb Accounts Shipping API
  slug: open-reverb-shipping-api
- collection_type: open
  name: Reverb Accounts Shop API
  slug: open-reverb-shop-api
- collection_type: open
  name: Reverb Accounts Wants API
  slug: open-reverb-wants-api
- collection_type: open
  name: Reverb API
  slug: open-reverb
common:
- group: company
  title: ''
  type: Blog
  url: https://reverb.com/news
- group: agent
  href: https://artifacts.apis.io/reverb/agentic-access/reverb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reverb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reverb/security/reverb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reverb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reverb/security/reverb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reverb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reverb/authentication/reverb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reverb-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reverbdotcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reverbdotcom
- group: company
  title: ''
  type: Website
  url: https://reverb.com/
- group: other
  title: ''
  type: Developer
  url: https://reverb.com/page/api
- group: commercial
  href: https://artifacts.apis.io/reverb/plans/reverb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reverb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reverb/rate-limits/reverb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reverb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reverb/finops/reverb-finops.yml
  title: ''
  type: FinOps
  url: finops/reverb-finops.yml
created: '2026-05-08'
description: Reverb is a marketplace for musicians to buy and sell new, used, and vintage musical instruments and gear, owned by Etsy. The Reverb API is a HATEOAS hypermedia REST API using application/hal+json, with interactive Swagger documentation and an X-Auth-Token header authentication scheme.
finops:
- has_sources: true
  method: generated
  name: Reverb Finops
  primary_unit: ''
  service_category: Marketplace
  slug: reverb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reverb.png
layout: provider
modified: '2026-10-06'
name: Reverb
nav: Providers
network: true
overview: 'Reverb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including REST API, Accounts API, Articles API, and 18 more. Tagged areas include Marketplace, Music, Instruments, and E-Commerce.


  The Reverb catalog on APIs.io includes 1 Spectral governance ruleset.


  Reverb''s developer surface includes engineering blog, authentication, and 10 more developer resources.'
plans:
- name: Reverb Plans Pricing
  plan_count: 2
  slug: reverb-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Reverb Rate Limits
  slug: reverb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Reverb API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 2
  slug: reverb-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.5
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reverb/reverb-2026-10-11T125212.png
security:
- kind: authentication
  name: Reverb Authentication
  slug: reverb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reverb Domain Security
  slug: reverb-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Reverb Vulnerability Disclosure
  slug: reverb-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: reverb
tags:
- Marketplace
- Music
- Instruments
- E-Commerce
website: https://reverb.com/
---
