---
access_model:
  confidence: low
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Mercury Edge Connect is EnergyHub's standardized integration framework for connecting DER providers (thermostat, battery, EV, EV charger, and solar inverter manufacturers) to the Mercury/Edge DERMS pl
  name: EnergyHub Mercury Edge Connect API
  slug: mercury-edge-connect-api
- description: The Marketplace API integrates the Mercury/Edge DERMS platform with utility marketplace providers and online retailers so that a consumer buying a DER device can be pre-enrolled in a utility demand-re
  name: EnergyHub Marketplace API
  slug: marketplace-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/energyhub/security/energyhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energyhub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/energyhub/authentication/energyhub-authentication.yml
  title: EnergyHub authentication profile (mutual TLS, probed)
  type: Authentication
  url: authentication/energyhub-authentication.yml
- group: design
  href: https://artifacts.apis.io/energyhub/conformance/energyhub-conformance.yml
  title: EnergyHub standards conformance
  type: Conformance
  url: conformance/energyhub-conformance.yml
- group: design
  href: https://artifacts.apis.io/energyhub/lifecycle/energyhub-lifecycle.yml
  title: EnergyHub API lifecycle posture
  type: Lifecycle
  url: lifecycle/energyhub-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/energyhub/packages/energyhub-packages.yml
  title: EnergyHub package registry sweep
  type: Packages
  url: packages/energyhub-packages.yml
- group: agent
  href: https://artifacts.apis.io/energyhub/llms/energyhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energyhub-llms.txt
- group: build
  href: https://artifacts.apis.io/energyhub/integrations/_index.yml
  title: EnergyHub DER partner integrations catalog
  type: Integrations
  url: integrations/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.energyhub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.energyhub.com/home/en-us/
- group: other
  title: ''
  type: Platform
  url: https://www.energyhub.com/edge-derms-platform/platform-overview
- group: build
  title: ''
  type: Integrations
  url: https://www.energyhub.com/edge-derms-platform/utility-integrations
- group: company
  title: ''
  type: Partners
  url: https://www.energyhub.com/der-partner-ecosystem
- group: start
  title: ''
  type: Signup
  url: https://www.energyhub.com/der-partner-ecosystem/become-a-partner
- group: company
  title: ''
  type: Blog
  url: https://www.energyhub.com/news-announcements
- group: company
  title: ''
  type: About
  url: https://www.energyhub.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.energyhub.com/careers
- group: operate
  title: ''
  type: Support
  url: https://www.energyhub.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.energyhub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.energyhub.com/privacy-policy
- group: docs
  title: ChargingRewards app user guide (the only public documentation section)
  type: UserGuide
  url: https://help.energyhub.com/articles/chargingrewards/overview
- group: other
  title: ''
  type: Patents
  url: https://www.energyhub.com/patents
- group: other
  title: ''
  type: Resources
  url: https://www.energyhub.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/energyhub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/energyhub/
- group: commercial
  href: https://artifacts.apis.io/energyhub/terms/energyhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/energyhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/energyhub/privacy/energyhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energyhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/energyhub/eligibility/energyhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/energyhub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/energyhub/ai-preferences/energyhub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/energyhub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/energyhub/data-license/energyhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/energyhub-data-license.yml
created: '2026-07-27'
description: 'EnergyHub is a Brooklyn, New York distributed energy resource management system (DERMS) vendor and an independent subsidiary of Alarm.com (Nasdaq ALRM), operating in its home market of the United States. Its Edge DERMS platform (formerly marketed as Mercury DERMS) lets electric utilities enroll, forecast, dispatch, and measure customer-owned distributed energy resources - smart thermostats, batteries, electric vehicles and EV chargers, solar inverters, and commercial and industrial loads - as virtual power plants, and the company says it has been running load control programs since 2009. EnergyHub sits squarely in the private middle layer of the energy value chain. It is not a utility, not a retailer, and not a market operator, so no consumer energy data mandate applies to it: there is no Green Button obligation, no Consumer Data Right designation, and no Ontario regulation in play. Its API posture is honestly partner-only and entirely undocumented in public. Two APIs are publicly
  announced by the company - the Mercury Edge Connect API, which EnergyHub states is "based on the Open ADR standard", and a Marketplace API for demand-response pre-enrollment at the device point of sale - but neither has public reference documentation, a published base URI, a schema, or a self-serve signup. The knowledge base at help.energyhub.com serves a public landing page while every technical guide and device-partner integration article behind it is gated by an Okta SSO login. A live host at mec.energyhub.com answers TLS with a valid DigiCert certificate and rejects every anonymous request with "400 No required SSL certificate was sent", which is mutual-TLS client-certificate enforcement rather than a public API. No consumer usage or billing data API exists for third parties, and no open grid or market data is published, so EnergyHub is closed on both the consumer-data and the market-data axis, and a developer gets in only by signing a commercial or DER partner agreement.'
image: https://ez7jkrb8oox.exactdn.com/app/uploads/2024/10/favicon.png
layout: provider
modified: '2026-07-27'
name: EnergyHub
nav: Providers
network: true
overview: 'EnergyHub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Utilities, Electricity, and Grid.


  EnergyHub''s developer surface includes authentication, documentation, signup flow, engineering blog, support, and 24 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 23.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/energyhub/energyhub-2026-08-07T164917.png
security:
- kind: authentication
  name: EnergyHub Authentication
  slug: energyhub-authentication
  summary_line: mutualTLS · 2 schemes
- kind: domain-security
  name: EnergyHub Domain Security
  slug: energyhub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: energyhub
tags:
- Energy
- United States
- Utilities
- Electricity
- Grid
- DERMS
- Distributed Energy Resources
- Demand Response
- Virtual Power Plant
- OpenADR
- EV Charging
- Solar
- Energy Storage
- Smart Thermostats
website: https://www.energyhub.com/
---
