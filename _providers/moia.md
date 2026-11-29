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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: MOIA provides mobility services; public API documentation is hosted on their help site but no machine‑readable contract was found.
  name: MOIA API
  slug: moia-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/moia/vendors/moia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moia/security/moia-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moia/well-known/moia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moia-security.txt
- group: agent
  href: https://artifacts.apis.io/moia/well-known/moia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moia-well-known.yml
- group: other
  href: https://artifacts.apis.io/moia/hosts/moia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moia-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moia.io/en-US/terms
- group: operate
  title: ''
  type: Support
  url: https://help.moia.io/hc/de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moia.io/en-US/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.moia.io/en-US/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.moia.io/
- group: auth
  href: https://artifacts.apis.io/moia/security/moia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moia/security/moia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moia.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.moia.io/
- group: commercial
  href: https://artifacts.apis.io/moia/terms/moia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moia/privacy/moia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moia/eligibility/moia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moia/ai-preferences/moia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moia/data-license/moia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moia-data-license.yml
coverage:
  checked: '2026-11-17'
  detail: The help.moia.io documentation site provides only HTML pages without an OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://help.moia.io/hc/de
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: MOIA America is an autonomous mobility solutions provider that develops and operates self‑driving vehicle services for cities and businesses. Based in Belmont, California, MOIA offers a turnkey platform combining autonomous vehicle technology, mobility‑as‑a‑service software, and operational support to expand transportation access, improve community connectivity, and advance sustainable urban mobility. The company conducts on‑road testing in multiple U.S. markets, including Los Angeles, Austin, and Orlando, and partners with municipalities to shape the future of mobility.
image: https://www.moia.io/dist/assets/images/sharing-image.jpg
layout: provider
modified: '2026-10-13'
name: MOIA
nav: Providers
network: true
overview: 'MOIA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Mobility, Ridepooling, Transportation, Cities, and Software.


  MOIA''s developer surface includes support, documentation, and 17 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.8
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moia/moia-2026-11-03T135804.png
security:
- kind: domain-security
  name: MOIA Domain Security
  slug: moia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MOIA Vulnerability Disclosure
  slug: moia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: moia
tags:
- Autonomous Mobility
- Ridepooling
- Transportation
- Cities
- Software
website: https://www.moia.io
---
