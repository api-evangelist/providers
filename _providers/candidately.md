---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documented on the Guides page, but no machine-readable contract found.
  name: Candidately API
  slug: candidately-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/candidately/plans/candidately-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/candidately-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/candidately/security/candidately-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/candidately-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/candidately/llms/candidately-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candidately-llms.txt
- group: auth
  href: https://artifacts.apis.io/candidately/well-known/candidately-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/candidately-security.txt
- group: agent
  href: https://artifacts.apis.io/candidately/well-known/candidately-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/candidately-well-known.yml
- group: other
  href: https://artifacts.apis.io/candidately/hosts/candidately-hosts.yml
  title: ''
  type: Hosts
  url: hosts/candidately-hosts.yml
- group: other
  href: https://artifacts.apis.io/candidately/vendors/candidately-vendors.yml
  title: ''
  type: Vendors
  url: vendors/candidately-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.candidately.com/legal/terms-of-use-candidately
- group: operate
  title: ''
  type: StatusPage
  url: https://candidately.statuspage.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.candidately.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.candidately.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.candidately.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.candidately.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.candidately.com/blog
- group: auth
  href: https://artifacts.apis.io/candidately/security/candidately-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/candidately-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/candidately/security/candidately-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candidately-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.candidately.com/
coverage:
  checked: '2026-12-13'
  detail: Guides page is HTML without a machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.candidately.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Candidately provides AI-powered tools for recruitment agencies, enhancing candidate rediscovery, resume building, job board creation, and talent marketplace functionalities. Backed by Y Combinator, it integrates with ATS platforms like Bullhorn and CRM systems such as Salesforce, offering a branded portal experience that automates resume formatting, candidate ranking, and client collaboration, aiming to accelerate hiring processes and improve agency productivity. The platform emphasizes data security, GDPR compliance, and high uptime, serving over 500 agencies worldwide.
image: https://www.candidately.com/en/opengraph-image?931f2830ff972418
layout: provider
modified: '2026-12-13'
name: Candidately
nav: Providers
network: true
overview: 'Candidately is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Artificial Intelligence, Staffing, and Software-as-a-Service.


  Candidately''s developer surface includes pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Candidately Plans Pricing
  plan_count: 1
  slug: candidately-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 24.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Candidately Domain Security
  slug: candidately-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Candidately Vulnerability Disclosure
  slug: candidately-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: candidately
tags:
- Company
- Recruiting
- Artificial Intelligence
- Staffing
- Software-as-a-Service
website: https://www.candidately.com/
---
