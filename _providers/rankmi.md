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
- description: Public API documentation not found; the website provides no machine‑readable spec.
  name: Rankmi API
  slug: rankmi-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rankmi/well-known/rankmi-status-interno-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rankmi-status-interno-security.txt
- group: agent
  href: https://artifacts.apis.io/rankmi/well-known/rankmi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankmi-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankmi/hosts/rankmi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rankmi-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankmi/vendors/rankmi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rankmi-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rankmi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rankmi
- group: auth
  href: https://artifacts.apis.io/rankmi/security/rankmi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankmi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rankmi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rankmi.com/terminos-y-condiciones
- group: company
  title: ''
  type: Blog
  url: https://www.rankmi.com/blog
created: '2026-12-20'
description: Rankmi provides an AI‑powered human resources management platform for companies across Latin America. It integrates payroll, talent development, benefits, and internal communication, applying machine‑learning to automate repetitive HR tasks, improve decision‑making, and deliver analytics. The solution supports Chile, Mexico, Peru, Argentina, Colombia and other markets, offering a unified cloud‑based system for managing employee information, payroll processing, performance reviews, and employee engagement.
image: https://www.rankmi.com/hubfs/ia-nativa.png
layout: provider
modified: '2026-12-20'
name: Rankmi
nav: Providers
network: true
overview: 'Rankmi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Artificial Intelligence, Payroll, Talent Management, and Latin America.


  Rankmi''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 18.8
      score: 11.7
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rankmi Domain Security
  slug: rankmi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rankmi
tags:
- Human Resources
- Artificial Intelligence
- Payroll
- Talent Management
- Latin America
website: https://www.rankmi.com
---
