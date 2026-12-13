---
access_model:
  confidence: high
  label: Free · Anonymous undocumented data feeds · No developer program
  onboarding: unknown
  pricing: free
  public: true
  source:
  - documentation
  - probes
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-12'
api_count: 5
apis:
- description: The undocumented JSON endpoint behind SaskPower's public "Where Your Power Comes From" page. A single anonymous GET — no key, no signup, no referer check — returns the province's current supply pictur
  name: SaskPower Power Use Dashboard Data
  slug: saskpower-power-use-dashboard-data
- description: A genuinely published, anonymous RSS 2.0 feed of SaskPower's planned power outages, opened by the visible "RSS feed" link on the Outages Planned for Necessary Maintenance page. Each item carries a tit
  name: SaskPower Planned Outages RSS Feed
  slug: saskpower-planned-outages-rss-feed
- description: The undocumented JSON endpoint behind SaskPower's public outage map, found in the markup of the Outage Map and Updates page alongside the KML reference and fetched anonymously with no key, no signup a
  name: SaskPower Live Outage JSON Feed
  slug: saskpower-live-outage-json-feed
- description: 'The KML data feed behind SaskPower''s public outage map, referenced directly in the markup of the Outage Map and Updates page and served anonymously from the outagemap.saskpower.com host. It returns a '
  name: SaskPower Outage Map KML Feed
  slug: saskpower-outage-map-kml-feed
- description: The KML data feed behind SaskPower's Smart Meter Installation Map, requested by the site's own SP.scripts.js bundle and served anonymously from the Sitecore content handler. It returns a KML 2.1 docum
  name: SaskPower Smart Meter Installation Map KML Feed
  slug: saskpower-smart-meter-installation-map-kml-feed
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/saskpower/security/saskpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saskpower-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/saskpower/authentication/saskpower-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saskpower-authentication.yml
- group: design
  href: https://artifacts.apis.io/saskpower/conventions/saskpower-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saskpower-conventions.yml
- group: design
  href: https://artifacts.apis.io/saskpower/errors/saskpower-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/saskpower-error-codes.yml
- group: design
  href: https://artifacts.apis.io/saskpower/lifecycle/saskpower-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/saskpower-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/saskpower/conformance/saskpower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saskpower-conformance.yml
- group: build
  href: https://artifacts.apis.io/saskpower/examples/saskpower-examples.yml
  title: ''
  type: Examples
  url: examples/saskpower-examples.yml
- group: docs
  href: https://artifacts.apis.io/saskpower/json-schema/saskpower-power-use-dashboard.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/saskpower-power-use-dashboard.schema.json
- group: agent
  href: https://artifacts.apis.io/saskpower/llms/saskpower-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saskpower-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.saskpower.com/
- group: company
  title: ''
  type: About
  url: https://www.saskpower.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saskpower.com/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saskpower.com/-/media/SaskPower/Accounts-and-Services/Policy-Digital-TermsConditions.ashx
- group: commercial
  title: ''
  type: Privacy
  url: https://www.saskpower.com/footer/how-we-do-business/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saskpower.com/footer/how-we-do-business/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.saskpower.com/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.saskpower.com/accounts/power-rates/power-supply-rates
- group: start
  title: ''
  type: Login
  url: https://www.saskpower.com/profile/my-dashboard
- group: start
  title: ''
  type: SignUp
  url: https://www.saskpower.com/accounts/mysaskpower/your-account/access-your-mysaskpower-account
- group: company
  title: ''
  type: Blog
  url: https://www.saskpower.com/about-us/Our-Company/Blog
- group: operate
  title: ''
  type: NewsReleases
  url: https://www.saskpower.com/about-us/media-information/news-releases
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saskpower
- group: learn
  title: ''
  type: YouTube
  url: http://www.youtube.com/user/Poweringthefuture
- group: docs
  title: ''
  type: Documentation
  url: https://www.saskpower.com/our-power-future/our-electricity/electrical-system/where-your-power-comes-from
- group: other
  href: https://artifacts.apis.io/saskpower/privacy/saskpower-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/saskpower-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/saskpower/eligibility/saskpower-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saskpower-eligibility.yml
created: '2026-07-27'
description: 'SaskPower — the Saskatchewan Power Corporation — is the Crown corporation that owns and runs essentially the whole electricity value chain in the province of Saskatchewan, Canada. Established in 1929 as the Saskatchewan Power Commission and continued as the Saskatchewan Power Corporation in 1949 under The Power Corporation Act, it is owned by the provincial government through Crown Investments Corporation and reports to a Minister Responsible rather than to shareholders. It generates, transmits, distributes and retails power to more than 550,000 customers across roughly 652,000 square kilometres on more than 160,000 kilometres of line, from a fleet of coal, natural gas, hydro, wind and solar facilities totalling about 5,437 MW. Unlike Ontario or Alberta there is no competitive wholesale market operator sitting beside it — SaskPower is generator, wires company and retailer at once. Its API posture is the exact inverse of a regulated open-banking-style utility: no consumer energy
  data mandate applies to it at all. Saskatchewan has no Green Button regulation (Ontario and Nova Scotia do), Canada has no national energy consumer data right, and the Green Button Alliance states plainly that it has no information about any Green Button deployment in Saskatchewan. Smart meter usage data is visible only to the account holder inside MySaskPower behind an Azure AD B2C login; there is no consented third-party data-sharing API, no ESPI/Green Button surface, and no accreditation scheme. What SaskPower does publish — and publishes wide open, anonymously, with no key, no signup and no rate limit — is grid and system data: a live JSON feed of provincial system demand, generation by fuel type, net interchange and historical peak demand behind the public "Where Your Power Comes From" page, a second JSON feed listing current outages by service region, an RSS feed of planned outages, and two KML feeds driving the outage and smart-meter installation maps. None of it is documented as
  an API, versioned, or covered by a developer program: the former SaskPower ESB developer portal at api-info.saskpower.com no longer resolves, and api.saskpower.com is a live TIBCO/Mashery gateway that answers every public path with ERR_596_SERVICE_NOT_FOUND. Open market data, closed consumer data, and no published door for a developer to knock on.'
examples:
- key_count: 6
  name: SaskPower Outages Response
  slug: saskpower-outages-response
- key_count: 17
  name: SaskPower Power Use Dashboard Response
  slug: saskpower-power-use-dashboard-response
image: https://www.saskpower.com/-/media/saskpower/logo.png?la=en&h=92&w=344&hash=2F4CBFD7B403E69A4530EB778FAD7A1E
json_schemas:
- name: SaskPower Live Outage JSON Feed
  property_count: 6
  slug: saskpower-outages.schema
- name: SaskPower Power Use Dashboard Data
  property_count: 17
  slug: saskpower-power-use-dashboard.schema
layout: provider
modified: '2026-07-27'
name: SaskPower
nav: Providers
network: true
overview: 'SaskPower is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Canada, Utilities, Electricity, and Grid.


  SaskPower''s developer surface includes authentication, code examples, privacy policy, support, pricing, signup flow, engineering blog, and 19 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.2
      score: 9.0
      weight: 0.15
    base: 18.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 10.2
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saskpower/saskpower-2026-09-02T154439.png
security:
- kind: authentication
  name: SaskPower Authentication
  slug: saskpower-authentication
  summary_line: none/oidc-human-login · 4 schemes
- kind: domain-security
  name: SaskPower Domain Security
  slug: saskpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saskpower
tags:
- Energy
- Canada
- Utilities
- Electricity
- Grid
- Smart Metering
- Crown Corporation
- Outages
- Renewables
- Open Data
website: https://www.saskpower.com/
---
