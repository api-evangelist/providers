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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MoneyLion provides banking, credit, investing and personal finance services via its platform. Documentation is available at the help site.
  name: MoneyLion API
  slug: moneylion-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/moneylion/llms/moneylion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneylion-llms.txt
- group: other
  href: https://artifacts.apis.io/moneylion/hosts/moneylion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneylion-hosts.yml
- group: other
  href: https://artifacts.apis.io/moneylion/vendors/moneylion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moneylion-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moneylion.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.moneylion.com/media/membership-agreement
- group: start
  title: ''
  type: Login
  url: https://web.moneylion.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoneyLion
- group: auth
  href: https://artifacts.apis.io/moneylion/security/moneylion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneylion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moneylion.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.moneylion.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moneylion.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.moneylion.com
coverage:
  checked: '2026-12-16'
  detail: Help site renders documentation via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://help.moneylion.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: MoneyLion is a financial technology company offering banking, credit, investing, and personal finance tools through its mobile app and web platform. It aims to empower consumers to manage money, build credit, save, and invest, providing services such as cash advances, loans, credit‑builder products, checking and savings accounts, and managed investing. The company serves millions of customers across the United States, focusing on accessible, digital‑first financial solutions.
image: https://r2.moneylion.com/production-7e06df4/_next/static/media/moneylion-image-preview.d7bd3746.png
layout: provider
modified: '2026-12-16'
name: MoneyLion
nav: Providers
network: true
overview: 'MoneyLion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Credit, and Investing.


  MoneyLion''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.4
      score: 9.4
      weight: 0.15
    base: 15.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoneyLion Domain Security
  slug: moneylion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moneylion
tags:
- Company
- Fintech
- Banking
- Credit
- Investing
website: https://www.moneylion.com
---
