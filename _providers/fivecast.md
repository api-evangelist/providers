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
api_count: 1
apis:
- description: Fivecast provides an open-source intelligence platform suite. Documentation is at the company website.
  name: Fivecast Platform
  slug: fivecast-platform
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.fivecast.com/news/security-and-policing-2026/
- group: auth
  href: https://artifacts.apis.io/fivecast/security/fivecast-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fivecast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fivecast/well-known/fivecast-get-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fivecast-get-security.txt
- group: company
  title: ''
  type: Newsroom
  url: https://www.fivecast.com/news/
- group: start
  title: ''
  type: Login
  url: https://www.fivecast.com/login/
- group: auth
  href: https://artifacts.apis.io/fivecast/security/fivecast-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fivecast-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fivecast/security/fivecast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fivecast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fivecast/well-known/fivecast-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fivecast-security.txt
- group: agent
  href: https://artifacts.apis.io/fivecast/well-known/fivecast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fivecast-well-known.yml
- group: other
  href: https://artifacts.apis.io/fivecast/hosts/fivecast-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fivecast-hosts.yml
- group: other
  href: https://artifacts.apis.io/fivecast/vendors/fivecast-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fivecast-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fivecast/security/fivecast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fivecast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fivecast.com
- group: company
  title: ''
  type: Blog
  url: https://www.fivecast.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fivecast.com/privacy-policy/
coverage:
  checked: '2026-12-02'
  detail: Company site renders documentation via JavaScript, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.fivecast.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Fivecast delivers an open-source intelligence (OSINT) platform that aggregates, analyzes, and visualizes data from public web sources to support national security, law enforcement, corporate security, and financial crime investigations. Founded in Australia, the company provides AI‑powered products such as ONYX, MATRIX, LUNEX, and OPENSCREEN, serving government agencies, police departments, Fortune 50 firms, and international organizations. Its solutions enable real‑time threat detection, due‑diligence, and risk assessment across border security, defense intelligence, and compliance use cases.
layout: provider
modified: '2026-12-02'
name: Fivecast
nav: Providers
network: true
overview: 'Fivecast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, OSINT, Intelligence, Security, and Artificial Intelligence.


  Fivecast''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.9
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fivecast Domain Security
  slug: fivecast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fivecast Vulnerability Disclosure
  slug: fivecast-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fivecast Trust Center
  slug: fivecast-trust-center
  summary_line: GDPR
slug: fivecast
tags:
- Company
- OSINT
- Intelligence
- Security
- Artificial Intelligence
website: https://www.fivecast.com
---
