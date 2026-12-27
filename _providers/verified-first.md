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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/verified-first/vendors/verified-first-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verified-first-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/verified-first/plans/verified-first-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verified-first-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://verifiedfirst.com/compliance/
- group: agent
  href: https://artifacts.apis.io/verified-first/llms/verified-first-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verified-first-llms.txt
- group: agent
  href: https://artifacts.apis.io/verified-first/well-known/verified-first-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verified-first-well-known.yml
- group: other
  href: https://artifacts.apis.io/verified-first/hosts/verified-first-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verified-first-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.verifiedfirst.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.verifiedfirst.com/status/verifiedfirst
- group: commercial
  title: ''
  type: Pricing
  url: https://verifiedfirst.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://verifiedfirst.com/get-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.verifiedfirst.com
- group: company
  title: ''
  type: Blog
  url: https://verifiedfirst.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.verifiedfirst.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VerifiedFirst
- group: auth
  href: https://artifacts.apis.io/verified-first/security/verified-first-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/verified-first-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/verified-first/security/verified-first-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verified-first-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifiedfirst.com/
- group: other
  href: https://artifacts.apis.io/verified-first/compliance/verified-first-compliance.yml
  title: ''
  type: Attestations
  url: compliance/verified-first-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.verifiedfirst.com/mcp
  - status: 403
    url: https://dev.verifiedfirst.com/mcp
  - status: 403
    url: https://drift.verifiedfirst.com/mcp
  - status: 401
    url: https://go.verifiedfirst.com/api/mcp
  - status: 200
    url: https://verifiedfirst.com/
  reason: no-developer-program
  state: none
created: '2026-10-27'
description: Verified First provides quality pre‑employment screening, criminal background checks, verifications, and drug testing for businesses. Their platform helps companies ensure safe hiring practices by offering comprehensive background check services, including identity verification, employment history, education validation, and drug testing, all delivered through an easy‑to‑use online portal.
image: https://i0.wp.com/verifiedfirst.com/wp-content/uploads/2019/01/VF-Logo-Color-Horizontal.pngngelist/verified-first/refs/heads/main/apis.yml
layout: provider
modified: '2026-10-27'
name: Verified First
nav: Providers
network: true
overview: 'Verified First is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Background Checks, Screening, Verification, and Employment.


  Verified First''s developer surface includes support, pricing, getting-started guide, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Verified First Plans Pricing
  plan_count: 4
  slug: verified-first-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 18.8
      score: 14.6
      weight: 0.15
    base: 25.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verified-first/verified-first-2026-11-03T145713.png
security:
- kind: domain-security
  name: Verified First Domain Security
  slug: verified-first-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Verified First Trust Center
  slug: verified-first-trust-center
  summary_line: SOC 2
slug: verified-first
tags:
- Company
- Background Checks
- Screening
- Verification
- Employment
website: https://verifiedfirst.com/
---
