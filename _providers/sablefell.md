---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/sablefell/security/sablefell-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sablefell-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sablefell/well-known/sablefell-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sablefell-security.txt
- group: agent
  href: https://artifacts.apis.io/sablefell/well-known/sablefell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sablefell-well-known.yml
- group: other
  href: https://artifacts.apis.io/sablefell/hosts/sablefell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sablefell-hosts.yml
- group: other
  href: https://artifacts.apis.io/sablefell/vendors/sablefell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sablefell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sablefell/security/sablefell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sablefell-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sablefell/security/sablefell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sablefell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sablefell.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sablefell.com/privacy/
- group: company
  title: ''
  type: Careers
  url: https://careers.sablefell.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sablefell/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sablefell.com/privacy/
coverage:
  checked: '2026-12-23'
  detail: Sablefell is a pre-launch cyber-defence model lab whose site (home, fellowship, privacy) offers only a "Defend my network" waitlist form and a Polymer-hosted careers board, with no developer docs, API reference or contract, and api.sablefell.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://sablefell.com/
  - status: 200
    url: https://sablefell.com/fellowship/
  - status: 200
    url: https://careers.sablefell.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sablefell is a London-based research lab (Sablefell Ltd, registered in England and Wales) training custom AI models for cyber defence, with a stated mission to defend Europe and its allies through sovereign defensive models trained on the defender's own knowledge of the systems they protect. Access is by waitlist ("Defend my network"); it also runs the Sablefell Research Fellowship. It publishes no public API, developer documentation or SDKs. Backed by Seedcamp.
layout: provider
modified: '2026-12-23'
name: Sablefell
nav: Providers
network: true
overview: Sablefell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Artificial Intelligence, Cyber Defence, and Machine Learning.
random_paper: 18
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sablefell Domain Security
  slug: sablefell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sablefell Vulnerability Disclosure
  slug: sablefell-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sablefell
tags:
- Company
- Cybersecurity
- Artificial Intelligence
- Cyber Defence
- Machine Learning
- Research
- United Kingdom
website: https://sablefell.com
---
