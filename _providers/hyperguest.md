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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HyperGuest's unified connectivity API for travel demand partners and accommodation providers to exchange real-time availability, rates, and bookings directly with hotels. Access is partner-provisioned
  name: HyperGuest Connectivity API
  slug: hyperguest-connectivity-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/hyperguest/security/hyperguest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hyperguest-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperguest.com
- group: start
  title: ''
  type: SignUp
  url: https://app.hyperguest.com/
- group: start
  title: ''
  type: Login
  url: https://app.hyperguest.com/
- group: operate
  title: ''
  type: Support
  url: https://www.hyperguest.com/frequently-asked-questions-faqs
- group: company
  title: ''
  type: Blog
  url: https://www.hyperguest.com/industry-blog
- group: build
  title: ''
  type: Integrations
  url: https://www.hyperguest.com/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hyperguest.com/user-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperguest.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.hyperguest.com/security
- group: auth
  href: https://artifacts.apis.io/hyperguest/security/hyperguest-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hyperguest-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hyperguest.com/pci-dss-compliance
- group: design
  href: https://artifacts.apis.io/hyperguest/conformance/hyperguest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperguest-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hyperguest/security/hyperguest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperguest-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hyperguest/llms/hyperguest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperguest-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hyperguest/terms/hyperguest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hyperguest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hyperguest/privacy/hyperguest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hyperguest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hyperguest/compliance/hyperguest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hyperguest-compliance.yml
- group: other
  href: https://artifacts.apis.io/hyperguest/eligibility/hyperguest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hyperguest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hyperguest/ai-preferences/hyperguest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hyperguest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hyperguest/data-license/hyperguest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hyperguest-data-license.yml
created: '2026-07-17'
description: HyperGuest is a B2B hospitality distribution platform that connects hotels directly with travel demand partners through a single unified connectivity API, removing wholesaler and intermediary layers so accommodation suppliers and travel providers can transact real-time availability, rates, and bookings at 100% direct rates. The platform provides real-time inventory and pricing control, direct payment settlement, guest-data visibility, and an adaptive distribution engine (Revenue Compass) that tunes incentives and rates between guest acquisition and revenue maximization. HyperGuest integrates with 100+ PMS, channel manager, and travel-tech systems (Mews, Cloudbeds, SiteMinder, Oracle Opera Cloud, Shiji, D-Edge, TravelgateX, and more). It was surfaced as a portfolio company of Lightspeed Venture Partners and profiled into the API Evangelist network.
image: https://cdn.prod.website-files.com/63dcd07c76cffb83ef457ea8/63dcd07c76cffb5e63458041_Favicon%20Hyperguest.png
layout: provider
modified: '2026-07-19'
name: Hyperguest
nav: Providers
network: true
overview: 'Hyperguest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Travel, and Distribution.


  Hyperguest''s developer surface includes signup flow, support, engineering blog, and 18 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.12
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 24.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperguest/hyperguest-2026-07-25T221904.png
security:
- kind: domain-security
  name: Hyperguest Domain Security
  slug: hyperguest-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hyperguest Vulnerability Disclosure
  slug: hyperguest-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Hyperguest Trust Center
  slug: hyperguest-trust-center
  summary_line: PCI DSS, GDPR
slug: hyperguest
tags:
- Company
- Hospitality
- Hotels
- Travel
- Distribution
- Connectivity
- Booking
- Payments
website: https://www.hyperguest.com
---
