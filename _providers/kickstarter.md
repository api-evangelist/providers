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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/kickstarter/hosts/kickstarter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kickstarter-hosts.yml
- group: other
  href: https://artifacts.apis.io/kickstarter/vendors/kickstarter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kickstarter-vendors.yml
- group: build
  href: https://artifacts.apis.io/kickstarter/packages/kickstarter-packages.yml
  title: ''
  type: SDKs
  url: packages/kickstarter-packages.yml
- group: build
  href: https://artifacts.apis.io/kickstarter/packages/kickstarter-packages.yml
  title: ''
  type: Packages
  url: packages/kickstarter-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.kickstarter.com
- group: company
  title: ''
  type: Blog
  url: https://www.kickstarter.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.kickstarter.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kickstarter.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kickstarter.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.kickstarter.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kickstarter
- group: auth
  href: https://artifacts.apis.io/kickstarter/security/kickstarter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kickstarter-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kickstarter/well-known/kickstarter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kickstarter-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/kickstarter/terms/kickstarter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kickstarter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kickstarter/privacy/kickstarter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kickstarter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kickstarter/eligibility/kickstarter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kickstarter-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kickstarter/data-license/kickstarter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kickstarter-data-license.yml
created: '2026-07-17'
description: Kickstarter is a public-benefit crowdfunding platform where creators launch funding campaigns for creative projects — film, music, art, design, games, technology, publishing, and more — and backers pledge money to help bring them to life on an all-or-nothing funding model. Founded in 2009 and headquartered in Brooklyn, New York, it has channeled billions of dollars in pledges to hundreds of thousands of successfully funded projects. Kickstarter does not currently operate a public developer API program or developer portal; its GraphQL and REST endpoints power its own web and mobile clients and are not documented for third-party integration. The company does maintain an active open-source GitHub organization (including its iOS and Android app source), a help center, and a company blog. This API Evangelist profile tracks Kickstarter's public developer, security, and platform surface for discovery and enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kickstarter.png
layout: provider
modified: '2026-07-19'
name: Kickstarter
nav: Providers
network: true
overview: 'Kickstarter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Crowdfunding, Fundraising, and Creators.


  Kickstarter''s developer surface includes engineering blog, signup flow, and 15 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kickstarter/kickstarter-2026-07-25T223727.png
security:
- kind: domain-security
  name: Kickstarter Domain Security
  slug: kickstarter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kickstarter
tags:
- Company
- Consumer
- Crowdfunding
- Fundraising
- Creators
- Payments
- Marketplace
- Public Benefit Corporation
website: https://www.kickstarter.com
---
