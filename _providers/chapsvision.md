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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/chapsvision/security/chapsvision-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chapsvision-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/chapsvision/llms/chapsvision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chapsvision-llms.txt
- group: auth
  href: https://artifacts.apis.io/chapsvision/well-known/chapsvision-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chapsvision-support-security.txt
- group: auth
  href: https://artifacts.apis.io/chapsvision/well-known/chapsvision-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chapsvision-security.txt
- group: auth
  href: https://artifacts.apis.io/chapsvision/well-known/chapsvision-chapsvision-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chapsvision-chapsvision-security.txt
- group: agent
  href: https://artifacts.apis.io/chapsvision/well-known/chapsvision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chapsvision-well-known.yml
- group: other
  href: https://artifacts.apis.io/chapsvision/hosts/chapsvision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chapsvision-hosts.yml
- group: other
  href: https://artifacts.apis.io/chapsvision/vendors/chapsvision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chapsvision-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chapsvision/security/chapsvision-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chapsvision-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chapsvision/security/chapsvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chapsvision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chapsvision.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.chapsvision.com/en-us/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chapsvision.com/en-us/privacy-policies/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chapsvision.com/en-us/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://support.chapsvision.com/coheriscrm/Login
- group: operate
  title: ''
  type: Contact
  url: https://www.chapsvision.com/en-us/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chapsvision/
coverage:
  checked: '2026-11-24'
  detail: chapsvision.com is a corporate holding site whose llms.txt and homepage list product platforms (Argonos, Sinequa, SYSTRAN, Coheris) but no developer portal, API reference or contract; api.chapsvision.com did not answer and the dossier found no OpenAPI/AsyncAPI/GraphQL/MCP on any ChapsVision host.
  evidence:
  - status: 200
    url: https://chapsvision.com/llms.txt
  - status: 200
    url: https://www.chapsvision.com/en-us/
  - status: 0
    url: https://api.chapsvision.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: ChapsVision is a French enterprise AI software publisher founded in 2019, with around 1,000 staff and 2,000+ customers in 40+ countries. It runs three AI platforms - Argonos (data intelligence), Sinequa (enterprise search) and Chaps Agents (agentic AI) - plus brands such as SYSTRAN (translation), Coheris CRM, NP6 and Articque, with sovereign France/EU deployment. The ChapsVision parent site publishes no developer portal or public API of its own; APIs are offered under its product brands.
image: https://www.chapsvision.com/wp-content/uploads/2025/09/chaps-vision-logo.png
layout: provider
modified: '2026-11-24'
name: ChapsVision
nav: Providers
network: true
overview: 'ChapsVision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise Search, Data Intelligence, and OSINT.


  ChapsVision''s developer surface includes support and 16 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chapsvision/chapsvision-2026-12-08T195814.png
security:
- kind: domain-security
  name: ChapsVision Domain Security
  slug: chapsvision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChapsVision Vulnerability Disclosure
  slug: chapsvision-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chapsvision
tags:
- Company
- Artificial Intelligence
- Enterprise Search
- Data Intelligence
- OSINT
- Translation
- France
website: https://chapsvision.com/
---
