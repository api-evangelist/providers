---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 14
apis:
- description: The authorization endpoints provide a token that will allow your service or application to call Kroger APIs.
  name: Kroger Authorization API (Partners)
  slug: kroger-authorization-api-partners
- description: The authorization endpoints provide a token that will allow your service or application to call Kroger APIs.
  name: Kroger Authorization API (Public)
  slug: kroger-authorization-api-public
- description: The Carts API provides access to create, view, and update a customers cart.
  name: Kroger Cart API (Partner)
  slug: kroger-cart-api-partner
- description: The Cart API allows you to add an item to an authenticated customers cart.
  name: Kroger Cart API (Public)
  slug: kroger-cart-api-public
- description: Catalog API integration let partners to access Krogers catalog data via available product endpoints. The catalog can be customized for the partners based on their needs and requirements.
  name: Kroger Catalog API
  slug: kroger-catalog-api
- description: Catalog API integration let partners to access Krogers catalog data via available product endpoints. The catalog can be customized for the partners based on their needs and requirements.
  name: Kroger Catalog API V2
  slug: kroger-catalog-api-v2
- description: The Identity API provides access to the profile information of an authenticated Kroger customer.
  name: Kroger Identity API
  slug: kroger-identity-api
- description: The Identity API allows you to access the profile ID of an authenticated customer.
  name: Kroger Identity API (Public)
  slug: kroger-identity-api-public
- description: Partner APIs enable official partners to access strategic functionality and data. Since the needs of our partners determine our Partner APIs, they are not open for public consumption.
  name: Kroger Location API (Partner)
  slug: kroger-location-api-partner
- description: The Locations API provides access to all locations, chains, and departments that are owned by The Kroger Co.
  name: Kroger Location API (Public)
  slug: kroger-location-api-public
- description: The Products API allows you to search the Kroger product catalog.Pagination.
  name: Kroger Products API (Partners)
  slug: kroger-products-api-partners
- description: The Products API allows you to search the Kroger product catalog.
  name: Kroger Products API (Public)
  slug: kroger-products-api-public
- description: Partner APIs related to integrating with a full-service delivery partner.
  name: Kroger Seamless Delivery API
  slug: kroger-seamless-delivery-api
- description: This contract outlines the APIs agreement for vendors seeking integration with Kroger as a locker vendor. The provided APIs enable partners to transmit unattended locker pickup orders state updates to
  name: Kroger Locker Integration APIs (Partners)
  slug: kroger-locker-integration-apis-partners
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/kroger/finops/kroger-finops.yml
  title: ''
  type: FinOps
  url: finops/kroger-finops.yml
- group: company
  title: ''
  type: Website
  url: https://kroger.com
- group: auth
  href: https://artifacts.apis.io/kroger/security/kroger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kroger-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/krogertechnology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kroger
- group: start
  title: Home | Kroger Developers
  type: Portal
  url: https://developer.kroger.com/
- group: auth
  href: https://artifacts.apis.io/kroger/authentication/kroger-authentication.yml
  title: Kroger Authentication Profile
  type: Authentication
  url: authentication/kroger-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kroger/scopes/kroger-scopes.yml
  title: Kroger OAuth Scopes
  type: OAuthScopes
  url: scopes/kroger-scopes.yml
- group: operate
  href: https://artifacts.apis.io/kroger/rate-limits/kroger-rate-limits.yml
  title: Kroger Rate Limits
  type: RateLimits
  url: rate-limits/kroger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kroger/plans/kroger-plans-pricing.yml
  title: Kroger Access Tiers
  type: Plans
  url: plans/kroger-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kroger/errors/kroger-problem-types.yml
  title: Kroger Error Catalog
  type: ErrorCatalog
  url: errors/kroger-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kroger/conventions/kroger-conventions.yml
  title: Kroger API Conventions
  type: Conventions
  url: conventions/kroger-conventions.yml
- group: design
  href: https://artifacts.apis.io/kroger/lifecycle/kroger-lifecycle.yml
  title: Kroger API Lifecycle
  type: Lifecycle
  url: lifecycle/kroger-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/kroger/sandbox/kroger-sandbox.yml
  title: Kroger Certification Environment
  type: Sandbox
  url: sandbox/kroger-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kroger/data-model/kroger-data-model.yml
  title: Kroger Data Model
  type: DataModel
  url: data-model/kroger-data-model.yml
- group: design
  href: https://artifacts.apis.io/kroger/conformance/kroger-conformance.yml
  title: Kroger Conformance
  type: Conformance
  url: conformance/kroger-conformance.yml
- group: build
  href: https://artifacts.apis.io/kroger/packages/kroger-packages.yml
  title: Kroger Client Libraries
  type: Packages
  url: packages/kroger-packages.yml
- group: agent
  href: https://artifacts.apis.io/kroger/mcp/kroger-mcp.yml
  title: Kroger MCP Candidate
  type: X-MCPServerCandidate
  url: mcp/kroger-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kroger/well-known/kroger-well-known.yml
  title: Kroger Well-Known Probe
  type: WellKnown
  url: well-known/kroger-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kroger/well-known/kroger-security.txt
  title: Kroger security.txt
  type: SecurityTxt
  url: well-known/kroger-security.txt
- group: auth
  href: https://artifacts.apis.io/kroger/security/kroger-vulnerability-disclosure.yml
  title: The Kroger Co - Vulnerability Disclosure Program
  type: VulnerabilityDisclosure
  url: security/kroger-vulnerability-disclosure.yml
- group: auth
  title: Kroger Security Disclosure
  type: Security
  url: https://bugcrowd.com/engagements/kroger-vdp
- group: docs
  title: Kroger API Basics
  type: Documentation
  url: https://developer.kroger.com/documentation/public/getting-started/apis
- group: start
  title: Kroger Quick Start
  type: GettingStarted
  url: https://developer.kroger.com/documentation/public/getting-started/quick-start
- group: docs
  title: Kroger API Reference
  type: APIReference
  url: https://developer.kroger.com/reference
- group: operate
  title: Kroger API Troubleshooting
  type: Support
  url: https://developer.kroger.com/documentation/support/api-troubleshooting/troubleshooting
- group: commercial
  title: Acceptable Use of Public APIs
  type: TermsOfService
  url: https://developer.kroger.com/documentation/public/getting-started/acceptable-use
- group: commercial
  title: Kroger Privacy Policy
  type: PrivacyPolicy
  url: https://www.kroger.com/i/privacy-policy
- group: build
  title: Kroger Public APIs Postman Collection
  type: Postman
  url: https://developer.kroger.com/documentation/public/getting-started/postman
- group: commercial
  href: https://artifacts.apis.io/kroger/terms/kroger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kroger-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kroger/privacy/kroger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kroger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kroger/eligibility/kroger-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kroger-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kroger/ai-preferences/kroger-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kroger-ai-preferences.yml
created: '2024-11-14'
description: The Kroger Co. is the largest supermarket operator in the United States and runs a two-tier developer programme from developer.kroger.com. The Public tier is self-service after account and application registration and covers Products, Locations, Identity and Cart, each with a published daily call quota. The Partner tier — Carts, Catalog, Catalog V2, Identity, Locations, Products, Seamless Delivery and Locker Integration — is not self-service and requires a signed contractual agreement with Kroger. Every API is protected by OAuth 2.0 at api.kroger.com, with client-credentials access for catalogue and store data and authorization-code access, with explicit customer consent, for anything that touches a shopper's profile or cart. A separate certification environment runs at api-ce.kroger.com.
finops:
- has_sources: true
  method: derived
  name: Kroger Finops
  primary_unit: ''
  service_category: ''
  slug: kroger-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kroger.png
layout: provider
modified: '2026-09-16'
name: Kroger
nav: Providers
network: true
overview: 'Kroger is listed with 14 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Groceries, Grocery Retail, Retail, E-Commerce, and Product Catalog.


  Kroger''s developer surface includes developer portal, authentication, sandbox, documentation, getting-started guide, API reference, support, and 26 more developer resources.'
plans:
- name: Kroger Plans Pricing
  plan_count: 2
  slug: kroger-plans-pricing
press:
- date: ''
  title: Kroger CIO Discusses Digital Innovation Trends for ...
  url: https://ir.kroger.com/news/news-details/2024/Kroger-CIO-Discusses-Digital-Innovation-Trends-for-Grocery-Retail-in-2024/default.aspx
- date: ''
  title: Kroger Scales Generative AI Strategy with Google Cloud to ...
  url: https://www.prnewswire.com/news-releases/kroger-scales-generative-ai-strategy-with-google-cloud-to-drive-digital-growth-and-personalization-302657659.html
- date: ''
  title: Kroger links with AI retail analytics firm to boost ...
  url: https://www.grocerydive.com/news/kroger-partners-ai-retail-analytics-firm-intelligence-node/707091/
- date: ''
  title: Kroger Scales Generative AI Strategy with Google Cloud to ...
  url: https://ir.kroger.com/news/news-details/2026/Kroger-Scales-Generative-AI-Strategy-with-Google-Cloud-to-Drive-Digital-Growth-and-Personalization/default.aspx
- date: ''
  title: Kroger and Instacart Announce Expanded Relationship ...
  url: https://ir.kroger.com/news/news-details/2025/Kroger-and-Instacart-Announce-Expanded-Relationship-Investing-in-AI-to-Simplify-Customer-Experience-Improve-Efficiency/default.aspx
random_paper: 10
rate_limits:
- limit_count: 5
  name: Kroger Rate Limits
  slug: kroger-rate-limits
scopes:
- name: Kroger Scopes
  scope_count: 6
  slug: kroger-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 38.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.77
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 41.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kroger/kroger-2026-06-20T184156.png
security:
- kind: authentication
  name: Kroger Authentication
  slug: kroger-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kroger Domain Security
  slug: kroger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kroger Vulnerability Disclosure
  slug: kroger-vulnerability-disclosure
  summary_line: Bugcrowd
slug: kroger
tags:
- Groceries
- Grocery Retail
- Retail
- E-Commerce
- Product Catalog
- Store Locations
- Shopping Cart
- Loyalty
- OAuth
- Partner API
- Fortune 100
- Authentication
website: https://kroger.com
---
