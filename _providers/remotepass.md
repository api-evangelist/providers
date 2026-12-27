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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for payroll, HR, contractor management and related services. Documentation is available at the API reference page.
  name: Remotepass API
  slug: remotepass-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/remotepass/plans/remotepass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remotepass-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.remotepass.com/glossary/compliance
- group: agent
  href: https://artifacts.apis.io/remotepass/llms/remotepass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remotepass-llms.txt
- group: auth
  href: https://artifacts.apis.io/remotepass/well-known/remotepass-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/remotepass-help-security.txt
- group: agent
  href: https://artifacts.apis.io/remotepass/well-known/remotepass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remotepass-well-known.yml
- group: other
  href: https://artifacts.apis.io/remotepass/hosts/remotepass-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remotepass-hosts.yml
- group: other
  href: https://artifacts.apis.io/remotepass/vendors/remotepass-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remotepass-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remotepass.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.remotepass.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remotepass.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.remotepass.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.remotepass.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.remotepass.com/en/articles/6999169-how-to-setup-payroll-approval
- group: docs
  title: ''
  type: Documentation
  url: https://dev.remotepass.com/
- group: auth
  href: https://artifacts.apis.io/remotepass/security/remotepass-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/remotepass-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/remotepass/security/remotepass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remotepass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remotepass.com
coverage:
  checked: '2026-12-20'
  detail: API reference page exists but the OpenAPI URL returns HTML instead of a spec.
  evidence:
  - status: 200
    url: https://api-staging.remotepass.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Remotepass is a global payroll, Employer of Record (EOR) and contractor management platform founded in September 2020. It automates onboarding, payroll, compliance, multi‑currency payments and benefits for international teams, offering APIs for payroll, HR, spend cards and AI‑driven assistance. The platform serves enterprises and SMBs across 30+ countries, providing a unified solution for hiring, paying, and managing remote employees and contractors worldwide.
image: https://www.remotepass.com/wp-content/themes/rp/assets/images/og/remotepass-og-2026.jpg
layout: provider
modified: '2026-12-20'
name: Remotepass
nav: Providers
network: true
overview: 'Remotepass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payroll, Employer of Record, Contractor Management, and Global Hiring.


  Remotepass'' developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Remotepass Plans Pricing
  plan_count: 5
  slug: remotepass-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 18.8
      score: 22.0
      weight: 0.15
    base: 27.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remotepass Domain Security
  slug: remotepass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Remotepass Trust Center
  slug: remotepass-trust-center
  summary_line: HIPAA, GDPR
slug: remotepass
tags:
- Company
- Payroll
- Employer of Record
- Contractor Management
- Global Hiring
website: https://www.remotepass.com
---
