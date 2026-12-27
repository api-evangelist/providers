---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ofgem.gov.uk/about-us/join-ofgem/terms-and-conditions-employment
- group: auth
  href: https://artifacts.apis.io/ofgem/well-known/ofgem-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ofgem-security.txt
- group: other
  href: https://artifacts.apis.io/ofgem/hosts/ofgem-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ofgem-hosts.yml
- group: other
  href: https://artifacts.apis.io/ofgem/vendors/ofgem-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ofgem-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ofgem/security/ofgem-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ofgem-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ofgem/security/ofgem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ofgem-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ofgem.gov.uk/report-vulnerability
- group: agent
  href: https://artifacts.apis.io/ofgem/well-known/ofgem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ofgem-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ofgem/authentication/ofgem-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ofgem-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ofgem/scopes/ofgem-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ofgem-scopes.yml
- group: design
  href: https://artifacts.apis.io/ofgem/conformance/ofgem-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ofgem-conformance.yml
- group: design
  href: https://artifacts.apis.io/ofgem/lifecycle/ofgem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ofgem-lifecycle.yml
- group: company
  title: ''
  type: Website
  url: https://www.ofgem.gov.uk/
- group: company
  title: ''
  type: About
  url: https://www.ofgem.gov.uk/about-us
- group: start
  title: ''
  type: Portal
  url: https://www.ofgem.gov.uk/news-and-insight/data/data-portal
- group: docs
  title: ''
  type: Documentation
  url: https://www.ofgem.gov.uk/news-and-insight/data
- group: docs
  title: ''
  type: Documentation
  url: https://www.ofgem.gov.uk/data/ofgem-data-upcoming-release-calendar
- group: docs
  title: ''
  type: Documentation
  url: https://www.ofgem.gov.uk/energy-regulation/technology-and-innovation/digitalisation
- group: docs
  title: ''
  type: Documentation
  url: https://www.ofgem.gov.uk/sites/default/files/2021-11/Data_Best_Practice_Guidance_v1.pdf
- group: start
  title: ''
  type: Registry
  url: https://epr.ofgem.gov.uk/
- group: start
  title: ''
  type: Registry
  url: https://rer.ofgem.gov.uk/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.ofgem.gov.uk/report-vulnerability
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.ofgem.gov.uk/.well-known/security.txt
- group: company
  title: ''
  type: News
  url: https://www.ofgem.gov.uk/news-and-insight
- group: company
  title: ''
  type: Blog
  url: https://www.ofgem.gov.uk/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ofgem.gov.uk/rss.xml
- group: other
  title: ''
  type: Publications
  url: https://www.ofgem.gov.uk/publications
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ofgem
- group: operate
  title: ''
  type: Support
  url: https://www.ofgem.gov.uk/about-us/get-in-touch/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ofgem.gov.uk/ofgem-privacy-policy
- group: other
  title: ''
  type: Cookies
  url: https://www.ofgem.gov.uk/cookies
- group: other
  title: ''
  type: Accessibility
  url: https://www.ofgem.gov.uk/website-accessibility
- group: other
  title: ''
  type: Consultations
  url: https://www.ofgem.gov.uk/consultations
- group: other
  title: ''
  type: Guidance
  url: https://www.ofgem.gov.uk/guidance/we-are-launching-our-new-data-exchange-service
- group: other
  href: https://artifacts.apis.io/ofgem/privacy/ofgem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ofgem-privacy-policy.yml
coverage:
  checked: '2026-10-20'
  detail: Ofgem publishes no API or developer program; its data portal ships chart images and CSV/XLSX downloads, and the Electronic Public Register's GraphQL backend at epre-api.ofgem.gov.uk is undocumented with introspection disabled.
  evidence:
  - status: 200
    url: https://www.ofgem.gov.uk/news-and-insight/data/data-portal
  - status: 200
    url: https://epre-api.ofgem.gov.uk/graphql/
  reason: no-developer-program
  state: none
created: '2026-07-27'
description: 'Ofgem, the Office of Gas and Electricity Markets, is the non-ministerial government department that regulates the gas and electricity markets of Great Britain (England, Scotland and Wales), drawing its powers from the Gas Act 1986, the Electricity Act 1989 and the Energy Act 2023. It licenses the companies that make, transport and sell energy, sets the price cap, runs the RIIO network price controls, administers environmental and social schemes such as the Renewables Obligation, REGO and Feed-in Tariffs on behalf of government, grants and supervises the Smart Meter Communication Licence held by the Smart DCC, and imposes the Data Best Practice licence obligation that requires network licensees to treat Energy System Data as presumed open. It sits above the value chain rather than in it - it holds no customers, no meters and no wires. Its own API posture is the plain finding: Ofgem publishes NO API of any kind. There is no developer portal, no api., docs., data. or developer.
  subdomain, no OpenAPI, no CKAN endpoint. Market data is genuinely open but delivered as chart images, CSV and XLSX file downloads from the Ofgem Data Portal; consumer data does not exist here at all, because Great Britain mandated the smart-meter INFRASTRUCTURE rather than a consumer data right, and no CDR-equivalent obligation binds either Ofgem or the suppliers it licenses. Ofgem''s two operational registers - the Electronic Public Register and the Renewable Electricity Register - are login-gated applications whose backends are undocumented and unpublished. Ofgem is therefore a regulator that demands open, discoverable, interoperable data from the industry it supervises while shipping none of it programmatically itself.'
image: https://www.ofgem.gov.uk/sites/default/files/styles/uncropped_large/public/2021-06/ofgem-logo.jpg
layout: provider
modified: '2026-07-27'
name: Ofgem
nav: Providers
network: true
overview: 'Ofgem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  Ofgem''s developer surface includes authentication, developer portal, documentation, product news, engineering blog, support, and 29 more developer resources.'
random_paper: 6
scopes:
- name: Ofgem Scopes
  scope_count: 5
  slug: ofgem-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 34.1
    developer_ergonomics: 37.2
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 31.3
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
screenshot: https://apis.io/screenshots/ofgem/ofgem-2026-08-07T190026.png
security:
- kind: authentication
  name: Ofgem Authentication
  slug: ofgem-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Ofgem Domain Security
  slug: ofgem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ofgem Vulnerability Disclosure
  slug: ofgem-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ofgem
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Energy Markets
- Regulator
- Smart Metering
- Open Data
- Energy Regulation
- Renewables
- Great Britain
website: https://www.ofgem.gov.uk/
---
