---
access_model:
  confidence: high
  label: No public API program published
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
  - terms
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/sydney-airport/security/sydney-airport-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sydney-airport-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sydney-airport/security/sydney-airport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sydney-airport-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sydneyairport.com.au/
- group: other
  title: ''
  type: Corporate
  url: https://www.sydneyairport.com.au/corporate
- group: operate
  title: ''
  type: FlightStatus
  url: https://www.sydneyairport.com.au/flights/
- group: start
  title: ''
  type: PartnerPortal
  url: https://www.sydneyairport.com.au/infosyd
- group: auth
  href: https://artifacts.apis.io/sydney-airport/authentication/sydney-airport-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sydney-airport-authentication.yml
- group: other
  href: https://artifacts.apis.io/sydney-airport/authentication/sydney-airport-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: authentication/sydney-airport-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/sydney-airport/scopes/sydney-airport-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sydney-airport-scopes.yml
- group: agent
  href: https://artifacts.apis.io/sydney-airport/well-known/sydney-airport-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sydney-airport-well-known.yml
- group: design
  href: https://artifacts.apis.io/sydney-airport/conformance/sydney-airport-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sydney-airport-conformance.yml
- group: design
  href: https://artifacts.apis.io/sydney-airport/lifecycle/sydney-airport-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sydney-airport-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/sydney-airport/llms/sydney-airport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sydney-airport-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://www.sydneyairport.com.au/.well-known/security.txt
- group: operate
  title: ''
  type: Support
  url: https://www.sydneyairport.com.au/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.sydneyairport.com.au/corporate/media/corporate-newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sydneyairport.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sydneyairport.com.au/privacy
- group: other
  title: ''
  type: Copyright
  url: https://www.sydneyairport.com.au/copyright
- group: auth
  href: https://artifacts.apis.io/sydney-airport/well-known/sydney-airport-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sydney-airport-security.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sydneyairport/
- group: commercial
  href: https://artifacts.apis.io/sydney-airport/terms/sydney-airport-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sydney-airport-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sydney-airport/privacy/sydney-airport-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sydney-airport-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sydney-airport/eligibility/sydney-airport-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sydney-airport-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sydney-airport/ai-preferences/sydney-airport-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sydney-airport-ai-preferences.yml
created: '2026-07-28'
description: Sydney Airport Corporation Limited (ACN 082 578 809) operates Sydney Kingsford Smith Airport (IATA SYD, ICAO YSSY), Australia's principal international gateway, under private ownership by the Sydney Aviation Alliance consortium since its 2022 ASX delisting. In the travel distribution chain it is infrastructure rather than an intermediary - it sells no seats, holds no inventory, issues no PNRs, and sits outside the GDS and IATA NDC value chain entirely, monetising aeronautical charges, car parking, retail concessions and property instead. Its API posture is effectively nil - Sydney Airport publishes no developer portal, no API documentation, no OpenAPI, and no terms of use for machine access. Its public website is backed by undocumented JSON endpoints under /_a/ that return live flight and security wait-time data with no published contract, while its only credentialed partner surface, InfoSYD, is gated behind a ForgeRock OAuth 2.0 / OpenID Connect identity provider at id.syd.com.au
  and is restricted to airlines, ground handlers and on-airport tenants. The published terms of use expressly prohibit automated retrieval, scraping and indexing of the site, so there is public data but no public interface - and no documented exit path beyond an Australian Privacy Principle 12 personal-information access request.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-28'
name: Sydney Airport
nav: Providers
network: true
overview: 'Sydney Airport is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Australia, Airports, Aviation, and Airport Infrastructure.


  Sydney Airport''s developer surface includes authentication, support, engineering blog, and 22 more developer resources.'
random_paper: 2
scopes:
- name: Sydney Airport Scopes
  scope_count: 8
  slug: sydney-airport-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 19.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sydney-airport/sydney-airport-2026-09-02T161434.png
security:
- kind: authentication
  name: Sydney Airport Authentication
  slug: sydney-airport-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Sydney Airport Domain Security
  slug: sydney-airport-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sydney Airport Vulnerability Disclosure
  slug: sydney-airport-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: sydney-airport
tags:
- Travel
- Australia
- Airports
- Aviation
- Airport Infrastructure
- Transportation
- Flight Information
- Passenger Experience
website: https://www.sydneyairport.com.au/
---
