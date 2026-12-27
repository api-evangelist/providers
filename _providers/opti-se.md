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
  href: https://artifacts.apis.io/opti-se/security/opti-se-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opti-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opti-se/well-known/opti-se-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opti-se-security.txt
- group: agent
  href: https://artifacts.apis.io/opti-se/well-known/opti-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opti-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/opti-se/hosts/opti-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opti-se-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.opti.se/press
- group: auth
  href: https://artifacts.apis.io/opti-se/security/opti-se-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opti-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opti-se/security/opti-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opti-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opti.se/
- group: company
  title: ''
  type: Blog
  url: https://blog.opti.se/
- group: docs
  title: ''
  type: Documentation
  url: https://www.opti.se/om-oss
- group: start
  title: ''
  type: SignUp
  url: https://opti.app/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opti.se/integritet
- group: other
  href: https://artifacts.apis.io/opti-se/privacy/opti-se-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opti-se-privacy-policy.yml
coverage:
  checked: '2026-10-15'
  detail: The Opti website provides no machine‑readable API specification and no developer portal was found.
  evidence:
  - status: 200
    url: https://www.opti.se/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Opti is a Swedish fintech company offering digital savings and investment solutions. It provides a platform for personal and corporate customers to manage portfolios, pension funds, and sustainable investments. The service emphasizes transparent fees, automated savings, and a user-friendly interface, aiming to improve financial wellbeing through technology and data-driven insights.
image: https://www.opti.se/images/static/share.png
layout: provider
modified: '2026-10-15'
name: Opti
nav: Providers
network: true
overview: 'Opti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Savings, Investment, and Sweden.


  Opti''s developer surface includes engineering blog, documentation, signup flow, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opti-se/opti-se-2026-11-03T140716.png
security:
- kind: domain-security
  name: Opti Domain Security
  slug: opti-se-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opti Vulnerability Disclosure
  slug: opti-se-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opti-se
tags:
- Company
- Fintech
- Savings
- Investment
- Sweden
website: https://www.opti.se/
---
