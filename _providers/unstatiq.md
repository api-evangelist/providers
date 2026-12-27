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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/unstatiq/hosts/unstatiq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unstatiq-hosts.yml
- group: other
  href: https://artifacts.apis.io/unstatiq/vendors/unstatiq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unstatiq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unstatiq/security/unstatiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unstatiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unstatiq.com/
- group: start
  title: ''
  type: Login
  url: https://app.unstatiq.com/
- group: operate
  title: ''
  type: Contact
  url: https://unstatiq.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unstatiq
coverage:
  checked: '2026-12-24'
  detail: Unstatiq.com is a two-page Framer marketing site (home + contact, per its sitemap) that sells an AI payor-contract review web app at app.unstatiq.com via booked meetings, with no API docs, spec, llms.txt or developer program anywhere, and its GitHub org has no public repositories.
  evidence:
  - status: 200
    url: https://unstatiq.com/
  - status: 200
    url: https://unstatiq.com/sitemap.xml
  - status: 404
    url: https://unstatiq.com/docs
  - status: 200
    url: https://app.unstatiq.com/
  - status: 200
    url: https://api.github.com/orgs/unstatiq/repos
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Unstatiq is a Y Combinator-backed healthcare software company that uses AI to help managed care teams at hospitals review payor contracts and policy manuals, parsing the hundreds of pages of payor agreements and policies so teams can find terms, reimbursement rules and obligations quickly. The product is a web application at app.unstatiq.com sold through direct conversations; Unstatiq publishes no public API, developer documentation or machine-readable contract.
image: https://framerusercontent.com/assets/UELIYXA48NwFEoaqMn3n6iTMz6g.png
layout: provider
modified: '2026-12-24'
name: Unstatiq
nav: Providers
network: true
overview: Unstatiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Contract Management, and Managed Care.
plans:
- name: Unstatiq Plans Pricing
  plan_count: 0
  slug: unstatiq-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Unstatiq Rate Limits
  slug: unstatiq-rate-limits
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unstatiq Domain Security
  slug: unstatiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unstatiq
tags:
- Company
- Healthcare
- Artificial Intelligence
- Contract Management
- Managed Care
- Revenue Cycle
- Y Combinator
website: https://www.unstatiq.com/
---
