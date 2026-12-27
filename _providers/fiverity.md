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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/fiverity/hosts/fiverity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiverity-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiverity/vendors/fiverity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiverity-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.fiverity.com/sign-up-free
- group: company
  title: ''
  type: Newsroom
  url: https://www.fiverity.com/news
- group: auth
  href: https://artifacts.apis.io/fiverity/security/fiverity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiverity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fiverity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fiverity.com/platform
- group: company
  title: ''
  type: Blog
  url: https://www.fiverity.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fiverity.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fiverity.com/terms-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.fiverity.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.fiverity.com/careers
- group: company
  title: ''
  type: About
  url: https://www.fiverity.com/company
coverage:
  checked: '2026-12-02'
  detail: The provider's documentation at https://www.fiverity.com/platform contains no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.fiverity.com/platform
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: FiVerity is an anti‑fraud collaboration platform that enables financial institutions, fintechs, and crypto firms to share intelligence and combat organized fraud. The platform unites disparate data sources, provides contextualized risk assessments, and activates peer information sharing under Section 314(b) of the USA PATRIOT Act. It offers real‑time intel exchange, machine‑learning‑driven detection, and proactive alerts, helping banks and regulators prevent current and future fraud threats.
layout: provider
modified: '2026-12-02'
name: FiVerity
nav: Providers
network: true
overview: 'FiVerity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fraud Intelligence, Financial Services, Fraud Prevention, API Integration, and Fintech.


  FiVerity''s developer surface includes signup flow, documentation, engineering blog, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FiVerity Domain Security
  slug: fiverity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiverity
tags:
- Fraud Intelligence
- Financial Services
- Fraud Prevention
- API Integration
- Fintech
- BSA Compliance
website: https://www.fiverity.com/
---
