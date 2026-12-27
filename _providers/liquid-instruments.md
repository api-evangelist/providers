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
    cli: half
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Moku Scripting API is a RESTful HTTP interface served by the Moku device itself. A client first POSTs an empty JSON object to moku/claim_ownership to mint a Moku-Client-Key, then POSTs JSON parame
  name: Moku REST API
  slug: moku-rest-api
- description: The hosted identity service behind mokucli login, Moku Cloud Compile and licensed feature access. It publishes a full OpenID Connect discovery document at https://auth.liquidinstruments.com/.well-know
  name: Liquid Instruments Identity (OAuth 2.0 / OpenID Connect)
  slug: liquid-instruments-identity-oauth-20-openid-connect
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/liquid-instruments/security/liquid-instruments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquid-instruments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liquidinstruments.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apis.liquidinstruments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apis.liquidinstruments.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apis.liquidinstruments.com/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://apis.liquidinstruments.com/api/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://liquidinstruments.com/support/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.liquidinstruments.com/
- group: operate
  title: ''
  type: Community
  url: https://forum.liquidinstruments.com/
- group: company
  title: ''
  type: Blog
  url: https://liquidinstruments.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://liquidinstruments.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liquidinstruments
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/liquidinstruments/moku-examples
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/liquidinstruments/moku-examples
- group: commercial
  title: ''
  type: Pricing
  url: https://store.liquidinstruments.com/
- group: start
  title: ''
  type: SignUp
  url: https://liquidinstruments.com/my-account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liquidinstruments.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liquidinstruments.com/privacy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://liquidinstruments.com/terms/acceptable-use-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://apis.liquidinstruments.com/api/changelog/
- group: operate
  href: https://artifacts.apis.io/liquid-instruments/changelog/liquid-instruments-changelog.yml
  title: Moku API changelog (captured)
  type: ChangeLog
  url: changelog/liquid-instruments-changelog.yml
- group: build
  href: https://artifacts.apis.io/liquid-instruments/packages/liquid-instruments-packages.yml
  title: ''
  type: Packages
  url: packages/liquid-instruments-packages.yml
- group: build
  href: https://artifacts.apis.io/liquid-instruments/packages/liquid-instruments-packages.yml
  title: ''
  type: SDKs
  url: packages/liquid-instruments-packages.yml
- group: build
  href: https://artifacts.apis.io/liquid-instruments/cli/liquid-instruments-cli.yml
  title: ''
  type: CLI
  url: cli/liquid-instruments-cli.yml
- group: auth
  href: https://artifacts.apis.io/liquid-instruments/authentication/liquid-instruments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquid-instruments-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liquid-instruments/scopes/liquid-instruments-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liquid-instruments-scopes.yml
- group: agent
  href: https://artifacts.apis.io/liquid-instruments/well-known/liquid-instruments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquid-instruments-well-known.yml
- group: design
  href: https://artifacts.apis.io/liquid-instruments/conformance/liquid-instruments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquid-instruments-conformance.yml
- group: design
  href: https://artifacts.apis.io/liquid-instruments/errors/liquid-instruments-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/liquid-instruments-error-codes.yml
- group: design
  href: https://artifacts.apis.io/liquid-instruments/lifecycle/liquid-instruments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liquid-instruments-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liquid-instruments/conventions/liquid-instruments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liquid-instruments-conventions.yml
- group: design
  href: https://artifacts.apis.io/liquid-instruments/data-model/liquid-instruments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liquid-instruments-data-model.yml
- group: agent
  href: https://artifacts.apis.io/liquid-instruments/llms/liquid-instruments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquid-instruments-llms.txt
- group: commercial
  href: https://artifacts.apis.io/liquid-instruments/terms/liquid-instruments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liquid-instruments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liquid-instruments/privacy/liquid-instruments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liquid-instruments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liquid-instruments/eligibility/liquid-instruments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liquid-instruments-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liquid-instruments/ai-preferences/liquid-instruments-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liquid-instruments-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liquid-instruments/data-license/liquid-instruments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liquid-instruments-data-license.yml
created: '2026-08-04'
description: Liquid Instruments builds Moku, a family of software-defined, FPGA-reconfigurable test-and-measurement hardware platforms (Moku:Go, Moku:Lab, Moku:Pro, Moku:Delta) that replace a bench of traditional instruments — oscilloscope, spectrum analyzer, waveform generator, lock-in amplifier, PID controller, phasemeter, laser lock box, logic analyzer, FIR/digital filter box, frequency response analyzer and more — with one reconfigurable device. Every Moku exposes a RESTful HTTP control API served by the device itself on the local network, wrapped by first-party Python, MATLAB and LabVIEW client libraries plus the MokuCLI command-line utility, and the company runs a hosted OpenID Connect identity service for Moku Cloud Compile and licensed feature access. The company was founded out of gravitational-wave detection research and is headquartered in San Diego, California with offices in Canberra and Melbourne, Australia.
image: https://liquidinstruments.com/wp-content/uploads/2022/01/liquid-instruments-logo.svg
layout: provider
modified: '2026-08-04'
name: Liquid Instruments
nav: Providers
network: true
overview: 'Liquid Instruments is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Test and Measurement, Instrumentation, Hardware, and Oscilloscope.


  Liquid Instruments'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, code examples, pricing, and 31 more developer resources.'
random_paper: 1
scopes:
- name: Liquid Instruments Scopes
  scope_count: 5
  slug: liquid-instruments-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials/deviceCode/implicit/password
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 36.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 72.1
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquid-instruments/liquid-instruments-2026-08-07T171731.png
security:
- kind: authentication
  name: Liquid Instruments Authentication
  slug: liquid-instruments-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Liquid Instruments Domain Security
  slug: liquid-instruments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liquid-instruments
tags:
- Company
- Test and Measurement
- Instrumentation
- Hardware
- Oscilloscope
- Spectrum Analyzer
- Data Acquisition
- FPGA
- Photonics
- Scientific Instruments
- Electronics
- Laboratory
website: https://liquidinstruments.com/
---
