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
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rsa-insurance/security/rsa-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rsa-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rsainsurance.co.uk/
- group: company
  title: ''
  type: Website
  url: https://www.intactinsurance.co.uk/
- group: docs
  title: Tools and resources (broker tools index)
  type: Documentation
  url: https://www.rsainsurance.co.uk/brokers-and-partners/tools-resources/
- group: docs
  title: Broker frequently asked questions
  type: Documentation
  url: https://www.rsainsurance.co.uk/brokers-and-partners/faqs/
- group: start
  title: RSA Connect intermediary portal (login required)
  type: Portal
  url: https://www.rsaconnect.rsagroup.co.uk/portal/UKHome.aspx
- group: start
  title: RSA Online broker trading platform (login required)
  type: Portal
  url: https://www.rsaonline.rsagroup.com/AWE/Container.aspx?CurrentWorkflow=Logon&CurrentStep=Login
- group: start
  title: MID2 Motor Insurance Database portal
  type: Portal
  url: https://www.services1.rsagroup.co.uk/webappserver/midphase2public/
- group: start
  title: Connect intermediary portal (successor host for RSA Connect, login required)
  type: Portal
  url: https://www.connect.intactinsurance.co.uk/
- group: operate
  title: Broker support
  type: Support
  url: https://www.rsainsurance.co.uk/contact/broker-support/
- group: operate
  title: Contact Intact Insurance UK
  type: Support
  url: https://www.intactinsurance.co.uk/contact-us
- group: company
  title: News and insights
  type: Blog
  url: https://www.intactinsurance.co.uk/news
- group: commercial
  title: Privacy notice
  type: PrivacyPolicy
  url: https://www.rsainsurance.co.uk/privacy-notice/
- group: commercial
  title: Terms and conditions
  type: TermsOfService
  url: https://www.rsainsurance.co.uk/terms-conditions/
- group: auth
  title: Regulation — PRA authorised, FCA and PRA regulated, Financial Services Register No. 202323
  type: Compliance
  url: https://www.rsainsurance.co.uk/regulation/
- group: auth
  href: https://artifacts.apis.io/rsa-insurance/authentication/rsa-insurance-authentication.yml
  title: Access model — human-provisioned broker portal logins, no API authentication
  type: Authentication
  url: authentication/rsa-insurance-authentication.yml
- group: design
  href: https://artifacts.apis.io/rsa-insurance/conformance/rsa-insurance-conformance.yml
  title: Standards and regulatory conformance posture
  type: Conformance
  url: conformance/rsa-insurance-conformance.yml
- group: design
  href: https://artifacts.apis.io/rsa-insurance/lifecycle/rsa-insurance-lifecycle.yml
  title: Brand and estate lifecycle (RSA to Intact Insurance)
  type: Lifecycle
  url: lifecycle/rsa-insurance-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/rsa-insurance/llms/rsa-insurance-llms.txt
  title: Agent-facing summary of RSA's (absent) API surface
  type: LLMsTxt
  url: llms/rsa-insurance-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rsa
- group: other
  title: ''
  type: X
  url: https://x.com/rsagroup
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/rsainsurance
- group: commercial
  href: https://artifacts.apis.io/rsa-insurance/terms/rsa-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rsa-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rsa-insurance/privacy/rsa-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rsa-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rsa-insurance/eligibility/rsa-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rsa-insurance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rsa-insurance/ai-preferences/rsa-insurance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rsa-insurance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rsa-insurance/data-license/rsa-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rsa-insurance-data-license.yml
created: '2026-07-25'
description: 'RSA Insurance is a British property and casualty insurer whose lineage runs back to the Sun Fire Office of 1710, making it one of the oldest general insurance brands in the United Kingdom. It writes commercial lines through intermediaries — property, liability, motor fleet, marine, construction, engineering and renewable energy, cyber, professional and financial lines, rail, and accident and health — alongside a residual personal lines book. RSA Insurance Group was acquired by Intact Financial Corporation in 2021, and on 6 October 2025 RSA and NIG formally rebranded to Intact Insurance across the UK, Ireland and Europe; rsainsurance.co.uk now survives as a legacy broker-tools site while corporate, investor, careers and news content has moved to intactinsurance.co.uk. RSA has no public developer portal and publishes no self-serve API. developer., developers., docs. and api. subdomains do not serve (wildcard DNS resolves but no TLS service answers), and /developers, /api, /developer,
  /partners, /integrations and /brokers all return HTTP 404. Every integration surface is broker-gated behind a user ID and password issued to registered intermediaries: RSA Connect (the "Connect Intermediary Website"), RSA Online for intermediated personal home and commercial trading, RSA Claims Online, an eFNOL commercial property claims form, the MID2 Motor Insurance Database portal, and the RSAred risk management customer portal. Machine-to-machine trading reaches RSA the way it reaches most UK carriers — through broker software houses (Acturis, Applied, Open GI, SSP, Bravo Digital Trader) and the Polaris imarket commercial e-trading hub, which lists Intact among its participating insurers and runs on Polaris Standards rather than an openly documented carrier API. No ACORD, AL3, ACORD XML, NGDS or IVANS reference appears anywhere on RSA''s public site, and no Lloyd''s PPL, Whitespace or Blueprint Two participation was found. This is a partner-gated carrier with no public API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: RSA Insurance
nav: Providers
network: true
overview: 'RSA Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Property and Casualty, Commercial Lines, and Carrier.


  RSA Insurance''s developer surface includes documentation, developer portal, support, engineering blog, authentication, YouTube channel, and 21 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 16.6
      score: 21.0
      weight: 0.15
    base: 22.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 23.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rsa-insurance/rsa-insurance-2026-09-02T154150.png
security:
- kind: authentication
  name: RSA Insurance Authentication
  slug: rsa-insurance-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: RSA Insurance Domain Security
  slug: rsa-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rsa-insurance
tags:
- Insurance
- United Kingdom
- Property and Casualty
- Commercial Lines
- Carrier
- Claims
- Underwriting
website: https://www.rsainsurance.co.uk/
---
