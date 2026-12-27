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
- group: agent
  href: https://artifacts.apis.io/grayquesteducationfinance/llms/grayquesteducationfinance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grayquesteducationfinance-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grayquest.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grayquest.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/grayquesteducationfinance/hosts/grayquesteducationfinance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/grayquesteducationfinance-hosts.yml
- group: other
  href: https://artifacts.apis.io/grayquesteducationfinance/vendors/grayquesteducationfinance-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/grayquesteducationfinance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/grayquesteducationfinance/security/grayquesteducationfinance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grayquesteducationfinance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grayquest.com
coverage:
  checked: '2026-12-18'
  detail: JavaScript‑rendered front‑door page prevents machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://www.grayquest.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GrayQuest Education Finance provides a fee payment platform that enables educational institutes to collect tuition fees and offers parents options to pay fees monthly, upfront, or via zero‑cost EMIs. The service includes auto‑debit, payment reminders, and instant reconciliation, targeting Indian schools and their students' families.
layout: provider
modified: '2026-12-02'
name: Grayquesteducationfinance
nav: Providers
network: true
overview: Grayquesteducationfinance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fee Payments, Education Finance, Student Payments, and EMI.
random_paper: 37
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 7.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grayquesteducationfinance/grayquesteducationfinance-2026-12-08T213153.png
security:
- kind: domain-security
  name: Grayquesteducationfinance Domain Security
  slug: grayquesteducationfinance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grayquesteducationfinance
tags:
- Fee Payments
- Education Finance
- Student Payments
- EMI
website: https://www.grayquest.com
---
