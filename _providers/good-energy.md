---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The OpenID Connect / OAuth 2.0 identity provider behind Good Energy''s customer hub at account.goodenergy.co.uk. It is NOT a developer-facing API and Good Energy publishes no documentation for it — it '
  name: Good Energy Customer Identity (OpenID Connect)
  slug: good-energy-customer-identity-openid-connect
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/good-energy/security/good-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/good-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/good-energy/security/good-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodenergy.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.goodenergy.co.uk/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.goodenergy.co.uk/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/goodenergyuk
- group: other
  title: ''
  type: SignIn
  url: https://account.goodenergy.co.uk/
- group: auth
  href: https://artifacts.apis.io/good-energy/well-known/good-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/good-energy-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.goodenergy.co.uk/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/good-energy/well-known/good-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/good-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/good-energy/authentication/good-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/good-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/good-energy/scopes/good-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/good-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/good-energy/conformance/good-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/good-energy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/good-energy/llms/good-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/good-energy-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodenergy.co.uk/good-energy-tariffs/
- group: start
  title: ''
  type: SignUp
  url: https://www.goodenergy.co.uk/join/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodenergy.co.uk/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodenergy.co.uk/privacy-policy/
- group: company
  title: ''
  type: Partners
  url: https://www.goodenergy.co.uk/partners/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.goodenergy.co.uk/investors/
- group: operate
  title: ''
  type: Support
  url: https://www.goodenergy.co.uk/help/
- group: other
  href: https://artifacts.apis.io/good-energy/privacy/good-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/good-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/good-energy/eligibility/good-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/good-energy-eligibility.yml
created: '2026-07-27'
description: 'Good Energy is a British renewable energy supplier and green-technology installer founded in 1999 and headquartered in Chippenham, Wiltshire, acquired outright by Abu Dhabi based Esyasoft Investment Holding in March 2025 for GBP 99.4 million. It sits on the retail edge of the GB electricity value chain: a licensed supplier buying 100% renewable power directly from more than 2,000 British generators, the largest voluntary administrator of the Feed-in Tariff, an export/Smart Export Guarantee counterparty, and an installer of solar, batteries, heat pumps and EV chargers. Its API posture is honest and thin. The United Kingdom mandated smart-metering INFRASTRUCTURE, not a consumer data right: Good Energy is a Balancing and Settlement Code and Retail Energy Code party operating DCC-adopted SMETS2 smart meters — verified through an Ofgem regulatory-sandbox decision naming Good Energy Ltd and through Elexon BSC modification P459, which Good Energy itself raised to allow different supplier
  agents on import and export MSIDs where DCC-adopted smart meters are installed. That obligation produces no public API whatsoever. There is no UK equivalent of the Australian Consumer Data Right binding Good Energy, no Green Button, and no accredited-recipient scheme. No developer portal exists (developer., developers., docs. and data. subdomains do not resolve; /developers, /api and /docs return 404). Both sides are closed: consumer usage and billing data are reachable only by the account holder through the login-gated customer hub, and no open grid or market data is published — GB open energy data comes from NESO, Elexon and the DNOs, not from the supplier. The single machine-readable API artifact Good Energy exposes anonymously is the OpenID Connect discovery document of its customer-login identity provider.'
image: https://www.goodenergy.co.uk/wp-content/uploads/2021/11/cropped-good-energy-favicon-192x192.png
layout: provider
modified: '2026-07-27'
name: Good Energy
nav: Providers
network: true
overview: 'Good Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  Good Energy''s developer surface includes engineering blog, authentication, pricing, signup flow, support, and 18 more developer resources.'
random_paper: 0
scopes:
- name: Good Energy Scopes
  scope_count: 6
  slug: good-energy-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials/implicit/deviceCode/ciba
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    base: 21.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 24.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/good-energy/good-energy-2026-08-07T165801.png
security:
- kind: authentication
  name: Good Energy Authentication
  slug: good-energy-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Good Energy Domain Security
  slug: good-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Good Energy Vulnerability Disclosure
  slug: good-energy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: good-energy
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Renewables
- Smart Metering
- Solar
- EV Charging
- Energy Retail
website: https://www.goodenergy.co.uk/
---
