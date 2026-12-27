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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/applied-ev/well-known/applied-ev-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/applied-ev-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/applied-ev/well-known/applied-ev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/applied-ev-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/applied-ev/hosts/applied-ev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applied-ev-hosts.yml
- group: other
  href: https://artifacts.apis.io/applied-ev/vendors/applied-ev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/applied-ev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/applied-ev/security/applied-ev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/applied-ev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/applied-ev/security/applied-ev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applied-ev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.appliedev.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.appliedev.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appliedev.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appliedev.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.appliedev.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.appliedev.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appliedev
- group: commercial
  href: https://artifacts.apis.io/applied-ev/terms/applied-ev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/applied-ev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/applied-ev/privacy/applied-ev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/applied-ev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/applied-ev/eligibility/applied-ev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/applied-ev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/applied-ev/ai-preferences/applied-ev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/applied-ev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/applied-ev/data-license/applied-ev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/applied-ev-data-license.yml
coverage:
  checked: '2026-09-25'
  detail: Applied EV does not publish any developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.appliedev.com
  reason: no-developer-program
  state: none
created: '2026-09-25'
description: Applied EV is a Melbourne‑based mobility technology company developing autonomous electric freight and industrial vehicles. It offers a software‑defined platform with a proprietary Digital Backbone control system, enabling scalable autonomy for logistics, warehouse, and factory transport. The company provides hardware such as the Blanc Robot cabin‑less vehicle and a suite of power and control products, and partners with firms like Siemens, NXP, and Oxbotica to deliver end‑to‑end autonomous solutions.
image: https://www.appliedev.com/api/assets/5146586c-032d-4b18-90fc-2edeffc24a30
layout: provider
modified: '2026-09-25'
name: Applied Ev
nav: Providers
network: true
overview: 'Applied Ev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Autonomous Vehicles, Electric, and Logistics.


  Applied Ev''s developer surface includes documentation, support, engineering blog, and 16 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 13.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/applied-ev/applied-ev-2026-10-11T100010.png
security:
- kind: domain-security
  name: Applied Ev Domain Security
  slug: applied-ev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Applied Ev Vulnerability Disclosure
  slug: applied-ev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: applied-ev
tags:
- Company
- Mobility
- Autonomous Vehicles
- Electric
- Logistics
- Technology
- Robotics
- Electric Vehicles
- Software Defined Vehicles
- Internet of Vehicles
- Fleet Management
- Automotive
- Australia
website: https://www.appliedev.com/
---
