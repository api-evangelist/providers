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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.selectron.ch/en/
- group: operate
  title: ''
  type: Support
  url: https://www.selectron.ch/en/services-and-support/contact-sales-and-support/
- group: start
  title: ''
  type: Login
  url: https://cockpit.selectron.ch/de/Account/Login?ReturnUrl=%2Fen%2FDownload
- group: company
  title: ''
  type: Blog
  url: https://www.selectron.ch/en/media/press-releases/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.selectron.ch/en/footer/general-terms-of-business/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.selectron.ch/en/footer/data-protection/
- group: auth
  title: ''
  type: Compliance
  url: https://www.selectron.ch/en/company/
- group: auth
  title: ''
  type: Security
  url: https://www.selectron.ch/en/services-and-support/cybersecurity-services/
- group: auth
  href: https://artifacts.apis.io/selectron/security/selectron-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/selectron-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/selectron/security/selectron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selectron-domain-security.yml
- group: design
  href: https://artifacts.apis.io/selectron/conformance/selectron-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selectron-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selectron/llms/selectron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selectron-llms.txt
- group: commercial
  href: https://artifacts.apis.io/selectron/plans/selectron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selectron-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/selectron/privacy/selectron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/selectron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/selectron/compliance/selectron-compliance.yml
  title: ''
  type: Attestations
  url: compliance/selectron-compliance.yml
coverage:
  checked: '2026-08-17'
  detail: Selectron builds embedded rail control software that runs on its own on-vehicle hardware and ships its engineering toolchain (Symphony Suite) as licensed Windows desktop applications downloaded from the login-gated Cockpit portal — there is no web API, developer portal or machine-readable contract anywhere on selectron.ch, and api./developer./docs.selectron.ch do not resolve.
  evidence:
  - status: 404
    url: https://www.selectron.ch/openapi.json
  - status: 404
    url: https://www.selectron.ch/apis.json
  - status: 404
    url: https://www.selectron.ch/llms.txt
  - status: 404
    url: https://www.selectron.ch/.well-known/agent-card.json
  - status: 200
    url: https://www.selectron.ch/en/products-and-solutions-2026/software-and-tooling/
  - status: 200
    url: https://cockpit.selectron.ch/de/Account/Login
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: 'Selectron Systems AG is a Swiss rail-vehicle automation and safety supplier founded in 1956 in Lyss, Switzerland, and part of the Knorr-Bremse Group since 2015. Its core business is the Train Control and Management System (TCMS): freely programmable safety controllers and vehicle control units, centralised and decentralised remote I/O (Smartio RIOM), driver-cab displays and HMIs, wheel-slide protection, Ethernet switches, routers, converters and train-bus gateways, plus a rail cybersecurity line (Security Gateway, Threat Detection Solution with Irdeto, PKI and Cyber Resilience Act services). Engineering tooling ships as the Symphony Suite (Maestro Designer, CAP1131, SIM1131, POUtest1131, TOP1131, WDLD1131, SAND) distributed through the login-gated Cockpit portal. Products are certified to ISO/TS 22163 (IRIS), EN 61508 SIL 3, EN 50129 SIL 2, EN 50128 SIL 2 and IEC 62443 SL 2. Selectron publishes no public web API, developer portal or machine-readable contract.'
image: https://www.selectron.ch/media/0000-selectron/0000-selectron-logos/navigationheader-selectronlogo.png
layout: provider
modified: '2026-08-17'
name: Selectron
nav: Providers
network: true
overview: 'Selectron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Rail, Railway, Transportation, and Industrial Automation.


  Selectron''s developer surface includes support, engineering blog, and 13 more developer resources.'
plans:
- name: Selectron Plans Pricing
  plan_count: 0
  slug: selectron-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 20.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/selectron/selectron-2026-10-11T125656.png
security:
- kind: domain-security
  name: Selectron Domain Security
  slug: selectron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Selectron Vulnerability Disclosure
  slug: selectron-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: selectron
tags:
- Company
- Rail
- Railway
- Transportation
- Industrial Automation
- Embedded Systems
- Train Control
- TCMS
- Cybersecurity
- Operational Technology
- Switzerland
website: https://www.selectron.ch/en/
---
