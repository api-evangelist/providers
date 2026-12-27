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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: d ACCOUNT Connect (dアカウント・コネクト) is DOCOMO's carrier identity service for businesses, offering OpenID Connect based social login backed by network line authentication and device biometrics against roug
  name: d ACCOUNT Connect
  slug: d-account-connect
- description: The docomo Mail IMAP interface is the one machine-interface specification NTT DOCOMO publishes openly, without registration, to third-party developers. It documents how a mail client connects to the d
  name: docomo Mail IMAP Interface
  slug: docomo-mail-imap-interface
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/ntt-docomo/security/ntt-docomo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ntt-docomo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ntt-docomo/authentication/ntt-docomo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ntt-docomo-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ntt-docomo/well-known/ntt-docomo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ntt-docomo-well-known.yml
- group: other
  href: https://artifacts.apis.io/ntt-docomo/well-known/ntt-docomo-openid-configuration.json
  title: ''
  type: OpenIDConnectDiscovery
  url: well-known/ntt-docomo-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/ntt-docomo/conformance/ntt-docomo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ntt-docomo-conformance.yml
- group: design
  href: https://artifacts.apis.io/ntt-docomo/conventions/ntt-docomo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ntt-docomo-conventions.yml
- group: design
  href: https://artifacts.apis.io/ntt-docomo/lifecycle/ntt-docomo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ntt-docomo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://id.smt.docomo.ne.jp/src/dac/maintenance-g.html
- group: build
  href: https://artifacts.apis.io/ntt-docomo/packages/ntt-docomo-packages.yml
  title: ''
  type: Packages
  url: packages/ntt-docomo-packages.yml
- group: agent
  href: https://artifacts.apis.io/ntt-docomo/llms/ntt-docomo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ntt-docomo-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.docomo.ne.jp/
- group: company
  title: ''
  type: Website
  url: https://www.docomo.ne.jp/english/
- group: docs
  title: ''
  type: Documentation
  url: https://www.docomo.ne.jp/service/developer/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docomo.ne.jp/service/developer/policy/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docomo.ne.jp/utility/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.nttdocomo.co.jp/support/inquiry/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.docomo.ne.jp/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docomo.ne.jp/charge/
- group: start
  title: ''
  type: SignUp
  url: https://id.smt.docomo.ne.jp/cgi8/id/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docomo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ntt-docomo
- group: company
  title: ''
  type: Blog
  url: https://www.docomo.ne.jp/english/info/media_center/pr/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.docomo.ne.jp/info/news_release/
- group: commercial
  href: https://artifacts.apis.io/ntt-docomo/terms/ntt-docomo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ntt-docomo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ntt-docomo/privacy/ntt-docomo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ntt-docomo-privacy-policy.yml
created: '2026-07-25'
description: 'NTT DOCOMO, Inc. is Japan''s largest mobile network operator and a wholly owned subsidiary of Nippon Telegraph and Telephone (NTT), serving roughly 90 million mobile subscriptions in its home market of Japan across the docomo, ahamo and irumo brands, alongside the d ACCOUNT identity, d POINT loyalty, d Payment wallet and Lemino media franchises. In the telecom value chain DOCOMO is a facilities-based incumbent carrier — it owns the 5G radio, core and subscriber identity — but it does not sell that capability to developers directly. Its API posture is partner-gated and sales-led: the first-party "docomo Developer support" programme launched in 2013 was shut down on 31 March 2021 and its host no longer resolves, no developer, developers, docs, api or opengateway subdomain exists on docomo.ne.jp, and the only surviving public developer page documents handset and content technical information rather than any HTTP API. DOCOMO''s network APIs reach developers only through aggregation:
  the company participates in the GSMA Open Gateway initiative and signed a distribution partnership with Aduna, the Ericsson-and-carrier joint venture, on 29 January 2026 to expose CAMARA Number Verification and SIM Swap for international markets — a commitment announced in press releases, with nothing callable published first-party as of this profile. Enterprise and wholesale API traffic is redirected to sibling company NTT DOCOMO BUSINESS on a separate domain.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: NTT Docomo
nav: Providers
network: true
overview: 'NTT Docomo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Japan, Mobile Network Operator, Network APIs, and CAMARA.


  NTT Docomo''s developer surface includes authentication, documentation, support, pricing, signup flow, engineering blog, and 19 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 40.7
    discoverability: 67.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 26.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ntt-docomo/ntt-docomo-2026-08-07T185711.png
security:
- kind: authentication
  name: NTT Docomo Authentication
  slug: ntt-docomo-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: NTT Docomo Domain Security
  slug: ntt-docomo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ntt-docomo
tags:
- Telecommunications
- Japan
- Mobile Network Operator
- Network APIs
- CAMARA
- Open Gateway
- Aduna
- Carrier Identity
- SIM Swap
- Number Verification
- Carrier Billing
- 5G
website: https://www.docomo.ne.jp/
---
