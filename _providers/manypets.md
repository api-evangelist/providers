---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/manypets/security/manypets-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/manypets-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/manypets/security/manypets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manypets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manypets.com/uk/
- group: other
  title: ''
  type: Company
  url: https://many-group.com/
- group: company
  title: ''
  type: About
  url: https://manypets.com/uk/about/
- group: operate
  title: ''
  type: Support
  url: https://manypets.com/uk/help/
- group: operate
  title: ''
  type: Contact
  url: https://manypets.com/uk/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://manypets.com/uk/articles/
- group: company
  title: ''
  type: Press
  url: https://manypets.com/uk/press-office/
- group: company
  title: ''
  type: Careers
  url: https://many-group.com/careers/opportunities/
- group: company
  title: ''
  type: Partners
  url: https://many-group.com/partners/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boughtbymany
- group: start
  title: ''
  type: SignUp
  url: https://manypets.com/uk/quotes/uk-pio/
- group: start
  title: ''
  type: Login
  url: https://manypets.com/uk/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manypets.com/uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manypets.com/uk/privacy/
- group: other
  title: ''
  type: Accessibility
  url: https://manypets.com/uk/accessibility-statement/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/manypets_stock/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.manypets.com/
- group: design
  href: https://artifacts.apis.io/manypets/conformance/manypets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manypets-conformance.yml
- group: auth
  href: https://artifacts.apis.io/manypets/security/manypets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/manypets-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/manypets/packages/manypets-packages.yml
  title: ''
  type: Packages
  url: packages/manypets-packages.yml
- group: design
  href: https://artifacts.apis.io/manypets/lifecycle/manypets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/manypets-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/manypets/llms/manypets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manypets-llms.txt
created: '2026-08-01'
description: ManyPets (formerly Bought By Many, part of ManyGroup) is a digital-first pet insurance provider founded in 2012 by Steven Mendel and Guy Farley and headquartered in London, United Kingdom. The company sells lifetime dog, cat and multi-pet insurance direct to consumers in the UK, alongside a preventative flea/tick/worm plan, an online claims experience and unlimited 24/7 video vet consultations. Sister ManyGroup brands include ExoticDirect (exotic pet insurance) and VetBox (pet treatment subscriptions). ManyPets raised a $350M Series D led by EQT Growth in 2021 and has also operated in the United States and Sweden; the US book is transitioning to Odie. ManyPets does not publish a public developer portal or machine-readable API contract — its API is offered only through a gated partner programme (affiliate, widget, API partner, perk and custom solutions) operated at many-group.com/partners/.
image: https://manypets.com/uk/images/og.png
layout: provider
modified: '2026-08-01'
name: ManyPets
nav: Providers
network: true
overview: 'ManyPets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Pet Insurance, and Pet Care.


  ManyPets'' developer surface includes support, engineering blog, signup flow, and 21 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 16.6
      score: 28.0
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manypets/manypets-2026-10-11T191601.png
security:
- kind: domain-security
  name: ManyPets Domain Security
  slug: manypets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ManyPets Vulnerability Disclosure
  slug: manypets-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ManyPets Trust Center
  slug: manypets-trust-center
  summary_line: Cyber Essentials, ISO/IEC 27001, ISO/IEC 27001 SoA, PCI DSS v4.0.0, CSA STAR, GDPR
slug: manypets
tags:
- Company
- Insurance
- Insurtech
- Pet Insurance
- Pet Care
- Financial Services
- Consumer
- United Kingdom
website: https://manypets.com/uk/
---
