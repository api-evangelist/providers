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
api_count: 6
apis:
- description: CAMARA-aligned API that returns the timestamp of the last SIM swap (or whether a swap occurred within a caller-supplied window) for a given TIM mobile number. Used by banks and fintechs as a signal ag
  name: TIM SIM Swap
  slug: tim-sim-swap
- description: CAMARA Number Verification API that authenticates a mobile device by silently confirming the MSISDN bound to the active mobile data session against the number asserted by the application. Eliminates t
  name: TIM Number Verification
  slug: tim-number-verification
- description: KYC Match API that compares customer-supplied attributes (name, tax ID, date of birth, address) against TIM's subscriber records and returns per-attribute match scores. Used during onboarding to valid
  name: TIM Know Your Customer - Match
  slug: tim-know-your-customer-match
- description: 'Given an IP address observed by a relying party, returns the TIM mobile number (MSISDN) currently associated with that radio session. Intended for banking and payment apps that need to bind an in-app '
  name: TIM IP to MSISDN
  slug: tim-ip-to-msisdn
- description: Given an IP address, returns the TIM fixed-line or mobile number associated with the session. Extends IP-to-MSISDN to cover both mobile and broadband subscribers for fraud and access-control use cases
  name: TIM IP to Number
  slug: tim-ip-to-number
- description: CAMARA Device Location verification API offered by TIM Brasil Open Gateway. Confirms whether a mobile device is physically within a supplied geographic area at request time, supporting geofenced authe
  name: TIM Device Location
  slug: tim-device-location
artifact_total: 8
common:
- group: auth
  title: ''
  type: Security
  url: https://www.gruppotim.it/en/footer/responsible-disclosure.html
- group: auth
  href: https://artifacts.apis.io/tim-com/well-known/tim-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tim-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tim-com/well-known/tim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tim-com/hosts/tim-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tim-com/vendors/tim-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tim-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tim.it/use-case/verifica-identit%C3%A0-onboarding
- group: auth
  href: https://artifacts.apis.io/tim-com/security/tim-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tim-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tim-com/security/tim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gruppotim.it/en.html
- group: company
  title: TIM Italy
  type: Website
  url: https://www.tim.it
- group: company
  title: TIM Brasil
  type: Website
  url: https://www.tim.com.br
- group: start
  title: TIM Developer Portal (Italy)
  type: Portal
  url: https://developer.tim.it
- group: start
  title: TIM Open Gateway (Brazil)
  type: Portal
  url: https://www.tim.com.br/open-gateway
- group: docs
  title: TIM API Catalog
  type: Documentation
  url: https://developer.tim.it/apis-developer
- group: other
  title: CAMARA Project (Linux Foundation)
  type: Standards
  url: https://camaraproject.org/
- group: company
  title: ''
  type: About
  url: https://www.gruppotim.it/en/group.html
- group: operate
  title: TIM Brasil Open Gateway launch
  type: PressRelease
  url: https://www.tim.com.br/sobre-a-tim/sala-de-imprensa/press-releases/institucional/tim-lanca-novas-apis
- group: other
  title: Sparkle
  type: Subsidiary
  url: https://www.tisparkle.com/
- group: other
  title: Noovle
  type: Subsidiary
  url: https://www.noovle.com/
- group: other
  title: Telsy
  type: Subsidiary
  url: https://www.telsy.com/
- group: other
  title: Olivetti
  type: Subsidiary
  url: https://www.olivetti.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.gruppotim.it/en/investors.html
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TIMnewsroom
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/TIM
coverage:
  checked: '2026-12-19'
  detail: OpenAPI endpoints on api.tim.it return empty bodies or rendered shells, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.tim.it/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: TIM S.p.A. (formerly Telecom Italia) is the incumbent Italian telecommunications operator headquartered in Rome and one of the largest telcos in Europe. The group operates fixed and mobile networks across Italy under the TIM Consumer and TIM Enterprise brands, runs TIM Brasil (the second-largest mobile operator in Brazil), and owns a portfolio of technology subsidiaries including Sparkle (international connectivity and quantum-safe infrastructure), Noovle (cloud), Telsy (cybersecurity), and Olivetti (IT services). TIM exposes its mobile network as a programmable platform through the developer.tim.it portal in Italy and through TIM Open Gateway in Brazil, both implementing CAMARA-standard network APIs (SIM Swap, Number Verification, Know Your Customer, IP-to-MSISDN, IP-to- Number, Device Location) jointly defined by the Linux Foundation, TM Forum, and GSMA. These APIs let banks, fintechs, insurers, retailers, and online services authenticate users, detect SIM-swap fraud, verify
  customer identity, and locate devices using TIM's mobile network as the trust anchor. As of late 2025 TIM Brasil reported 50 million Open Gateway API queries across its catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tim-com.png
layout: provider
modified: '2026-05-25'
name: TIM
nav: Providers
network: true
overview: 'TIM is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Mobile Network Operator, Network APIs, CAMARA, and Open Gateway.


  TIM''s developer surface includes getting-started guide, developer portal, documentation, YouTube channel, and 20 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.4
      score: 12.4
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
    - latin-america
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tim-com/tim-com-2026-06-20T195400.png
security:
- kind: domain-security
  name: TIM Domain Security
  slug: tim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TIM Vulnerability Disclosure
  slug: tim-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tim-com
tags:
- Telecommunications
- Mobile Network Operator
- Network APIs
- CAMARA
- Open Gateway
- GSMA
- SIM Swap
- Number Verification
- KYC
- Identity
- Fraud Prevention
- Italy
- Brazil
- 5G
- Mobile
- Broadband
website: https://www.gruppotim.it/en.html
---
