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
  band: agent-aware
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
    error_semantics: documented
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Publicly reachable GraphQL endpoint served by the Craft CMS instance behind level.co. Introspection is enabled anonymously, but the published public schema scope is deliberately narrow — a `ping` quer
  name: Level Website Content GraphQL API
  slug: level-website-content-graphql-api
- description: 'The undocumented HTTPS backend the Level Home iOS and Android applications talk to. It is an AWS API Gateway fronted service that returns a `{"message": "..."}` JSON error envelope and an `x-request-i'
  name: Level Mobile Application Backend
  slug: level-mobile-application-backend
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/level-home/security/level-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/level-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://level.co/
- group: docs
  title: ''
  type: Documentation
  url: https://level.co/support/
- group: operate
  title: ''
  type: Support
  url: https://level.co/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://level.co/support/
- group: company
  title: ''
  type: Blog
  url: https://level.co/stories/
- group: operate
  title: ''
  type: PressReleases
  url: https://level.co/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LevelHome
- group: commercial
  title: ''
  type: Pricing
  url: https://level.co/all-products/
- group: start
  title: ''
  type: SignUp
  url: https://level.co/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://level.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.privacy.assaabloydss.com/en
- group: commercial
  title: ''
  type: Legal
  url: https://level.co/legal/
- group: other
  title: ''
  type: Warranty
  url: https://level.co/return-policy/
- group: company
  title: ''
  type: Partnerships
  url: https://level.co/partnerships/
- group: operate
  title: ''
  type: ContactForm
  url: https://level.co/contact-form/
- group: other
  title: ''
  type: FCC
  url: https://level.co/fcc/
- group: docs
  href: https://artifacts.apis.io/level-home/graphql/level-home.graphql
  title: ''
  type: GraphQL
  url: graphql/level-home.graphql
- group: agent
  href: https://artifacts.apis.io/level-home/well-known/level-home-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/level-home-well-known.yml
- group: build
  href: https://artifacts.apis.io/level-home/packages/level-home-packages.yml
  title: ''
  type: Packages
  url: packages/level-home-packages.yml
- group: agent
  href: https://artifacts.apis.io/level-home/llms/level-home-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/level-home-llms.txt
- group: design
  href: https://artifacts.apis.io/level-home/conformance/level-home-conformance.yml
  title: ''
  type: Conformance
  url: conformance/level-home-conformance.yml
- group: design
  href: https://artifacts.apis.io/level-home/errors/level-home-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/level-home-problem-types.yml
- group: design
  href: https://artifacts.apis.io/level-home/lifecycle/level-home-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/level-home-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/level-home/conventions/level-home-conventions.yml
  title: ''
  type: Conventions
  url: conventions/level-home-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/level-home/terms/level-home-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/level-home-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/level-home/eligibility/level-home-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/level-home-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/level-home/ai-preferences/level-home-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/level-home-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/level-home/data-license/level-home-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/level-home-data-license.yml
created: '2026-08-04'
description: Level Home is the Redwood City, California maker of the "invisible" Level smart lock family — Level Lock, Level Lock Pro, Level Bolt and Level Keypad — which hide the motor, radios and battery inside a standard-looking deadbolt. The locks speak Bluetooth LE, Thread and Matter, and work with Apple Home (including Apple Home Key), Google Home, Amazon Alexa and SmartThings rather than through a published third-party developer API. In September 2024 ASSA ABLOY acquired the Level Lock hardware business, brand and IP, which continues to operate as Level at level.co; the remaining Level Home, Inc. entity — the Level M multifamily software business, which also absorbed Dwelo — renamed itself Ambient Property Technologies and now sells smart access, apartment automation and building intelligence to multifamily owners with integrations into RealPage, Yardi, Entrata, ResMan and ButterflyMX. Level publishes no developer portal, no OpenAPI and no partner API documentation; the only publicly
  reachable machine-readable contracts are the Craft CMS GraphQL content endpoint behind level.co/api and the mobile application backend at api.level.co, which is undocumented and account-gated. Third-party developer access to Level devices is brokered by Seam, and local control is available through Matter/Thread.
image: https://level.co/images/logos/_1200x630_crop_center-center_82_none/level.png?mtime=1696960281
layout: provider
modified: '2026-08-04'
name: Level Home
nav: Providers
network: true
overview: 'Level Home is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Lock, Smart Home, Home Automation, IoT, and Access Control.


  Level Home''s developer surface includes documentation, support, engineering blog, pricing, signup flow, legal docs, and 23 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 31.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 31.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/level-home/level-home-2026-08-07T171558.png
security:
- kind: authentication
  name: Level Home Authentication
  slug: level-home-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Level Home Domain Security
  slug: level-home-domain-security
  summary_line: TLSv1.3 · DMARC
slug: level-home
tags:
- Smart Lock
- Smart Home
- Home Automation
- IoT
- Access Control
- Matter
- Threads
- Bluetooth LE
- Apple Home Key
- Consumer Hardware
- Multifamily
- PropTech
- GraphQL
website: https://level.co/
---
