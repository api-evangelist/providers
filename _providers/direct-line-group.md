---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/direct-line-group/security/direct-line-group-domain-security.yml
  title: Domain security posture
  type: DomainSecurity
  url: security/direct-line-group-domain-security.yml
- group: company
  title: Direct Line
  type: Website
  url: https://www.directline.com/
- group: company
  title: Churchill
  type: Website
  url: https://www.churchill.com/
- group: company
  title: Green Flag
  type: Website
  url: https://www.greenflag.com/
- group: company
  title: Privilege
  type: Website
  url: https://www.privilege.com/
- group: company
  title: Darwin
  type: Website
  url: https://www.darwin-insurance.com/
- group: company
  title: By Miles
  type: Website
  url: https://www.bymiles.co.uk/
- group: company
  title: Direct Line for Business
  type: Website
  url: https://www.directlineforbusiness.co.uk/
- group: company
  title: Aviva plc (parent)
  type: Website
  url: https://www.aviva.com/
- group: build
  title: Direct-Line-Group
  type: GitHubOrganization
  url: https://github.com/Direct-Line-Group
- group: operate
  title: Help and support
  type: Support
  url: https://www.directline.com/help
- group: commercial
  title: Website terms of use
  type: TermsOfService
  url: https://www.directline.com/legal/terms
- group: commercial
  title: U K Insurance Limited privacy notice
  type: PrivacyPolicy
  url: https://www.brandsprivacypolicy.co.uk/policy
- group: company
  title: Direct Line Magazine
  type: Blog
  url: https://www.directline.com/magazine
- group: company
  title: By Miles partnerships, brokers and affiliates
  type: Partners
  url: https://www.bymiles.co.uk/partners
- group: design
  href: https://artifacts.apis.io/direct-line-group/conformance/direct-line-group-conformance.yml
  title: Standards conformance posture
  type: Conformance
  url: conformance/direct-line-group-conformance.yml
- group: agent
  href: https://artifacts.apis.io/direct-line-group/llms/direct-line-group-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/direct-line-group-llms.txt
- group: commercial
  href: https://artifacts.apis.io/direct-line-group/terms/direct-line-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/direct-line-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/direct-line-group/privacy/direct-line-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/direct-line-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/direct-line-group/eligibility/direct-line-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/direct-line-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/direct-line-group/data-license/direct-line-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/direct-line-group-data-license.yml
created: '2026-07-25'
description: 'Direct Line Group is a United Kingdom personal-lines and small-commercial general insurance carrier, founded in 1985 as the UK''s first telephone-only motor insurer and listed on the London Stock Exchange from its 2012 IPO until Aviva plc completed its GBP 3.7 billion acquisition of the group on 1 July 2025. The group underwrites motor, home, pet, travel, landlord, breakdown and small-business insurance through the Direct Line, Churchill, Privilege, Darwin, By Miles, Direct Line for Business and Green Flag brands, and is regulated in its home market by the Financial Conduct Authority and the Prudential Regulation Authority. Its distribution is direct-to-consumer via telephone and web plus price-comparison-website placement (notably through the Darwin brand), rather than through broker or agency channels; it sold its brokered commercial business (NIG and FarmWeb) to RSA in September 2023, closing the one channel that would have carried standards-based broker integration. Its
  API posture is accordingly closed and partner-gated: as of 25 July 2026 the corporate domain directlinegroup.co.uk returns HTTP 301 to aviva.com, there is no developer.*, developers.* or docs.* host in DNS, every consumer brand site returns 404 on /developers, /api and /partners, and the only API host that exists — api.directlinegroup.co.uk, resolving to a MuleSoft Anypoint production load balancer — serves HTTP 403 behind an expired TLS certificate and requests a client certificate during the TLS handshake. There is no public self-serve developer portal, no downloadable OpenAPI, no GraphQL, no published webhook or event catalog, no public Postman workspace, and no ACORD reference anywhere in the group''s public material. Quote, bind, issue and FNOL are all consumer web and telephone journeys only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Direct Line Group
nav: Providers
network: true
overview: 'Direct Line Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Property and Casualty, Personal Lines, and Auto Insurance.


  Direct Line Group''s developer surface includes support, engineering blog, and 19 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.92
      facet: regulatory
      mean: 16.6
      score: 10.5
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/direct-line-group/direct-line-group-2026-07-25T212052.png
security:
- kind: domain-security
  name: Direct Line Group Domain Security
  slug: direct-line-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: direct-line-group
tags:
- Insurance
- United Kingdom
- Property and Casualty
- Personal Lines
- Auto Insurance
- Home Insurance
- Carrier
- Roadside Assistance
website: https://www.directline.com/
---
