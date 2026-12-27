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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/eis-group/security/eis-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eis-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eisgroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eisgroup.com/
- group: company
  title: ''
  type: Blog
  url: https://www.eisgroup.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.eisgroup.com/feed/
- group: company
  title: ''
  type: Newsroom
  url: https://www.eisgroup.com/company/newsroom/
- group: company
  title: ''
  type: Partners
  url: https://www.eisgroup.com/company/partners/
- group: company
  title: ''
  type: PartnerApplication
  url: https://www.eisgroup.com/company/partner-application/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eisgroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eisgroupltd
- group: operate
  title: ''
  type: Contact
  url: https://www.eisgroup.com/company/contact/
- group: operate
  title: ''
  type: Support
  url: https://www.eisgroup.com/company/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eisgroup.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eisgroup.com/privacy-statement/
- group: auth
  title: ''
  type: Compliance
  url: https://www.eisgroup.com/company#CertificationsRecognitions
- group: design
  href: https://artifacts.apis.io/eis-group/conformance/eis-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eis-group-conformance.yml
- group: build
  href: https://artifacts.apis.io/eis-group/packages/eis-group-packages.yml
  title: ''
  type: Packages
  url: packages/eis-group-packages.yml
- group: design
  href: https://artifacts.apis.io/eis-group/components/eis-group-components.yml
  title: ''
  type: Components
  url: components/eis-group-components.yml
- group: agent
  href: https://artifacts.apis.io/eis-group/llms/eis-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eis-group-llms.txt
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/eisgroup/ui-render
- group: auth
  title: ''
  type: Certifications
  url: https://machalliance.org/members/eis
- group: commercial
  href: https://artifacts.apis.io/eis-group/terms/eis-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eis-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eis-group/privacy/eis-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eis-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eis-group/compliance/eis-group-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eis-group-compliance.yml
- group: other
  href: https://artifacts.apis.io/eis-group/eligibility/eis-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eis-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eis-group/data-license/eis-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eis-group-data-license.yml
created: '2026-07-25'
description: EIS Group (EIS Ltd) is a United States core-systems vendor for insurance, founded in 2008 out of Exigen Insurance Solutions and headquartered in San Francisco, California. EIS sells the EIS Platform and EIS OneSuite — a cloud-native, microservices core suite covering customer management, policy administration, billing, and claims — across group benefits, property and casualty / general, protection, life and annuities, and pet insurance. EIS markets itself as API-first and claims thousands of open REST APIs (1,100 digital APIs announced in 2019, 9,000+ claimed for OneSuite) fronted by the EIS DXP API middleware, but none of that surface is public. There is no self-serve developer portal on eisgroup.com; the documentation host docs.eisgroup.com answers HTTP 401 behind an HTTP Basic realm named "EIS Group Users", so the entire API reference is a customer/partner login wall. No OpenAPI, Swagger, GraphQL, AsyncAPI, or public Postman collection could be retrieved. The only public
  code EIS ships is two open-source GitHub repositories (kraken-rules, ui-render), which are libraries rather than APIs. ACORD is attested only indirectly — an analyst evaluation hosted on eisgroup.com states the system integrates using "web services, APIs, RESTful APIs, ACORD and certified ACORD" — with no ACORD artifacts, AL3 mappings, or IVANS/agency-download detail published. What EIS does publish is a substantial certification posture — a certified MACH Alliance membership (Microservices, API-first, Cloud-native SaaS, Headless) and a full ISO stack covering 27001, 27701, 22301, 27017, 27018, 27035-1, 12207, 15288, 25000 and ISO/IEC 42001, which EIS announced in June 2025 as the first cloud-native insurance core platform provider to obtain. One first-party package is public, eis-ui-render on npm. This is the canonical United States core-systems posture — the APIs exist and are sold, but they are reachable only through a licensed implementation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: EIS Group
nav: Providers
network: true
overview: 'EIS Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United States, Core Systems, Policy Administration, and Claims.


  EIS Group''s developer surface includes documentation, engineering blog, support, and 23 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 16.6
      score: 16.0
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eis-group/eis-group-2026-07-25T213033.png
security:
- kind: domain-security
  name: EIS Group Domain Security
  slug: eis-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eis-group
tags:
- Insurance
- United States
- Core Systems
- Policy Administration
- Claims
- Billing
- Underwriting
- Property and Casualty
- Life Insurance
- Employee Benefits
- Insurtech
- ACORD
website: https://www.eisgroup.com/
---
