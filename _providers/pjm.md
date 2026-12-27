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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'PJM''s public wholesale market and system data catalogue, exposed as a REST API behind Azure API Management. Feeds include day-ahead and real-time hourly and five-minute LMPs, ancillary service prices '
  name: PJM Data Miner 2 API
  slug: pjm-data-miner-2-api
- description: The only fully anonymous PJM REST API found on the public surface. It backs the PJM Upcoming Changes page and returns the current planned-outage, delayed-data and impact notices for the whole PJM eToo
  name: PJM Messages Public Web Service
  slug: pjm-messages-public-api
- description: PJM's Open Access Same-Time Information System (OASIS) node, the FERC Order 889 obligation implemented against the NAESB Wholesale Electric Quadrant business practice standards. PJM states support for
  name: PJM OASIS Template API
  slug: pjm-oasis-template-api
- description: The REST authentication front door for every browserless/API integration with PJM eTools. A client POSTs to the PJM single sign-on service with X-OpenAM-Username and X-OpenAM-Password headers and rece
  name: PJM Browserless Authentication API
  slug: pjm-browserless-authentication-api
- description: The browserless REST interface to PJM InSchedule, the eTool market participants use to submit and retrieve bilateral internal energy transaction schedules and contracts. PJM's browserless authenticati
  name: PJM InSchedule Browserless API
  slug: pjm-inschedule-api
- description: The browserless XML-over-HTTP interface to eDART, PJM's Dispatcher Applications and Reporting Tool, used by transmission owners and generation owners to file and query transmission and generator outag
  name: PJM eDART Browserless API
  slug: pjm-edart-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/pjm/hosts/pjm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pjm-hosts.yml
- group: other
  href: https://artifacts.apis.io/pjm/vendors/pjm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pjm-vendors.yml
- group: build
  href: https://artifacts.apis.io/pjm/packages/pjm-packages.yml
  title: ''
  type: SDKs
  url: packages/pjm-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pjm.com/about-pjm/newsroom
- group: auth
  href: https://artifacts.apis.io/pjm/security/pjm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pjm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pjm/security/pjm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pjm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pjm.com/
- group: start
  title: ''
  type: APIPortal
  url: https://apiportal.pjm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pjm.com/markets-and-operations/etools
- group: start
  title: ''
  type: SignUp
  url: https://accountmanager.pjm.com/accountmanager/pages/public/new-user.jsf
- group: auth
  title: ''
  type: Authentication
  url: https://www.pjm.com/-/media/DotCom/etools/pjm-browserless-authentication-guide.pdf
- group: auth
  title: ''
  type: Security
  url: https://www.pjm.com/markets-and-operations/etools/security.aspx
- group: company
  title: ''
  type: Blog
  url: https://insidelines.pjm.com/
- group: learn
  title: ''
  type: Learning
  url: https://learn.pjm.com/
- group: operate
  title: ''
  type: Support
  url: https://pjm.my.site.com/publicknowledge/s/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pjm-interconnection
- group: commercial
  title: ''
  type: Legal
  url: https://www.pjm.com/about-pjm/legal
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apiportal.pjm.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.ashx
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-getting-started-guide.pdf
- group: operate
  title: ''
  type: FAQ
  url: https://learn.pjm.com/three-priorities/keeping-the-lights-on/data-miner-faqs.aspx
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx
- group: operate
  href: https://artifacts.apis.io/pjm/changelog/pjm-changelog.yml
  title: PJM Data Miner 2 structured changelog
  type: ChangeLog
  url: changelog/pjm-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.pjm.com/markets-and-operations/etools/upcoming-changes
- group: operate
  title: Data Miner feed retirement notices
  type: Deprecation
  url: https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx
- group: operate
  title: PJM Tech Change Forum
  type: Roadmap
  url: https://www.pjm.com/committees-and-groups/forums/tech-change-forum.aspx
- group: design
  href: https://artifacts.apis.io/pjm/lifecycle/pjm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pjm-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/pjm/authentication/pjm-authentication.yml
  title: PJM authentication profile
  type: Authentication
  url: authentication/pjm-authentication.yml
- group: design
  href: https://artifacts.apis.io/pjm/conventions/pjm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pjm-conventions.yml
- group: design
  href: https://artifacts.apis.io/pjm/errors/pjm-error-catalog.yml
  title: ''
  type: ErrorCatalog
  url: errors/pjm-error-catalog.yml
- group: start
  href: https://artifacts.apis.io/pjm/sandbox/pjm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pjm-sandbox.yml
- group: build
  href: https://artifacts.apis.io/pjm/packages/pjm-packages.yml
  title: ''
  type: Packages
  url: packages/pjm-packages.yml
- group: design
  href: https://artifacts.apis.io/pjm/conformance/pjm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pjm-conformance.yml
- group: design
  href: https://artifacts.apis.io/pjm/data-model/pjm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pjm-data-model.yml
- group: design
  href: https://artifacts.apis.io/pjm/vocabulary/pjm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pjm-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/pjm/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: docs
  href: https://artifacts.apis.io/pjm/json-schema/pjm-message.json
  title: ''
  type: JSONSchema
  url: json-schema/pjm-message.json
- group: agent
  href: https://artifacts.apis.io/pjm/well-known/pjm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pjm-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pjm/well-known/pjm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pjm-security.txt
- group: agent
  href: https://artifacts.apis.io/pjm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: PJM membership enrollment (fees for commercial data rights)
  type: Pricing
  url: https://www.pjm.com/about-pjm/member-services/membership-enrollment
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pjm.com/about-pjm/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pjm.com/-/media/DotCom/about-pjm/privacy-policy-and-notice.pdf
- group: other
  title: ''
  type: Glossary
  url: https://www.pjm.com/glossary
- group: commercial
  href: https://artifacts.apis.io/pjm/terms/pjm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pjm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pjm/privacy/pjm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pjm-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/pjm/data-license/pjm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pjm-data-license.yml
coverage:
  checked: '2026-12-22'
  detail: Provider's documentation is available as PDFs and HTML but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract is published.
  evidence:
  - status: 401
    url: https://api.pjm.com/api/v1/gen_by_fuel
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-27'
description: 'PJM Interconnection is the regional transmission organization (RTO) that operates the largest competitive wholesale electricity market in the United States, coordinating the movement of electricity across all or parts of Delaware, Illinois, Indiana, Kentucky, Maryland, Michigan, New Jersey, North Carolina, Ohio, Pennsylvania, Tennessee, Virginia, West Virginia and the District of Columbia for roughly 67 million people. PJM sits at the wholesale layer of the energy value chain — it has no retail customers, so no Green Button, ESPI or consumer data-sharing obligation applies to it. Its API posture is honestly "rich data, universally gated": PJM publishes a large machine-readable market data catalogue through the Data Miner 2 API at https://api.pjm.com/api/v1 and an Azure API Management developer portal at https://apiportal.pjm.com, but every feed returns HTTP 401 anonymously and a free subscription key is only issued after a PJM Tools account is registered and approved by a Customer
  Account Manager. Its one genuinely mandated interface is the FERC Order 889 / NAESB WEQ OASIS node, which is verifiably live and standards-conformant at https://pjmoasis.pjm.com, though template submission also requires an authenticated PJM SSO session. One genuinely anonymous PJM REST API does exist and is easy to miss: the Messages public web service at https://messages.pjm.com/messages/rest/public/messages, linked as "Web Service" from the Upcoming Changes page, returns the planned-outage and impact notices for the whole PJM tool estate with no credential, in XML or JSON.'
examples:
- key_count: 1
  name: PJM Interconnection Messages Public Response
  slug: pjm-messages-public-response
image: https://www.pjm.com/assets/MVC/responsive/img/pjm-logo.png
json_schemas:
- name: PJM Messages Public Web Service response
  property_count: 1
  slug: pjm-message
layout: provider
modified: '2026-10-06'
name: PJM Interconnection
nav: Providers
network: true
overview: 'PJM Interconnection is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Energy Markets, Electricity, and Grid.


  PJM Interconnection''s developer surface includes engineering blog, documentation, signup flow, authentication, support, legal docs, API reference, and 40 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 0
  name: PJM Interconnection Rate Limits
  slug: pjm-rate-limits
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.2
      score: 23.0
      weight: 0.15
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.88
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.1
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 10.2
    developer_ergonomics: 66.9
    discoverability: 71.4
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 42.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pjm/pjm-2026-08-17T081252.png
security:
- kind: authentication
  name: PJM Interconnection Authentication
  slug: pjm-authentication
  summary_line: apiKey/custom-session-token/mutualTLS/none · 5 schemes
- kind: domain-security
  name: PJM Interconnection Domain Security
  slug: pjm-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PJM Interconnection Vulnerability Disclosure
  slug: pjm-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: authenticate-a-browserless-client-to-pjm-etools
  slug: pjm-authenticate-browserless-etools
  url: https://artifacts.apis.io/pjm/skills/pjm-authenticate-browserless-etools.md
- name: query-a-pjm-data-miner-2-feed-with-paging
  slug: pjm-query-data-miner-feed
  url: https://artifacts.apis.io/pjm/skills/pjm-query-data-miner-feed.md
- name: watch-pjm-tool-change-and-outage-notices
  slug: pjm-watch-tool-change-notices
  url: https://artifacts.apis.io/pjm/skills/pjm-watch-tool-change-notices.md
slug: pjm
tags:
- Energy
- United States
- Energy Markets
- Electricity
- Grid
- System Operator
- Wholesale Electricity
- Transmission
- Market Data
- Demand Response
website: https://www.pjm.com/
---
