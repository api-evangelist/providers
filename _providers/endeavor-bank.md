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
  href: https://artifacts.apis.io/endeavor-bank/hosts/endeavor-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/endeavor-bank-hosts.yml
- group: other
  href: https://artifacts.apis.io/endeavor-bank/vendors/endeavor-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/endeavor-bank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.endeavor.bank/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.endeavor.bank/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.endeavor.bank/about/our-team/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.endeavor.bank/blog/endeavor-bank-updates-and-resources
- group: auth
  href: https://artifacts.apis.io/endeavor-bank/security/endeavor-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endeavor-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.endeavor.bank/
coverage:
  checked: '2026-12-01'
  detail: The provider's website offers no developer portal, API documentation, or public contract, indicating no public API program.
  evidence:
  - status: 200
    url: https://www.endeavor.bank/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Endeavor Bank is a financial services company that provides banking solutions to individuals and businesses. The organization focuses on delivering innovative digital banking experiences, including account management, payments, and lending services. While detailed public information about its API offerings is currently limited, the company is positioned to expand its digital platform to support third‑party integrations and fintech collaborations. Further investigation is required to uncover official developer resources, API documentation, and authentication mechanisms.
layout: provider
modified: '2026-12-01'
name: Endeavor Bank
nav: Providers
network: true
overview: 'Endeavor Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Digital Banking, Fintech, and Community Bank.


  Endeavor Bank''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Endeavor Bank Domain Security
  slug: endeavor-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: endeavor-bank
tags:
- Banking
- Financial Services
- Digital Banking
- Fintech
- Community Bank
website: https://www.endeavor.bank/
---
