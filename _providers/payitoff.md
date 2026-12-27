---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.payitoff.io'', ''status'': 301, ''note'': ''declared website redirects to https://array.com:443/products/student-loan-aid?utm_source=payitoff&utm_medium=website&utm_campaign=referral/ — a different registrable domain (payitoff.io -> array.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Array
  type: ParentCompany
  url: https://apis.io/providers/array/
- group: auth
  href: https://artifacts.apis.io/payitoff/security/payitoff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payitoff-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payitoff.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.array.com/v3.0/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.array.com/v3.0/
created: '2026-07-17'
description: Payitoff is an embedded-fintech platform that helps banks, lenders, credit unions, and fintech apps guide their customers through debt management and student-loan optimization. Its embeddable widgets and partner API let institutions surface personalized debt-payoff plans, federal student-loan repayment and forgiveness enrollment (IDR/PSLF), refinancing guidance, and consolidation workflows directly inside their own digital experiences. Payitoff was acquired by Array, the embeddable finance and consumer-credit platform, where it now powers the Student Loan Aid and broader debt product suite delivered through Array's embed layer. The developer surface is a partner-gated platform (sandbox, embed SDK, and partner portal) rather than a fully public, self-serve API. Payitoff is backed by Lightspeed Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payitoff.png
layout: provider
modified: '2026-07-21'
name: Payitoff
nav: Providers
network: true
overview: 'Payitoff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Debt Management, and Student Loans.


  Payitoff''s developer surface includes documentation and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payitoff/payitoff-2026-08-07T191641.png
security:
- kind: domain-security
  name: Payitoff Domain Security
  slug: payitoff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payitoff
tags:
- Company
- Financial Services
- Fintech
- Debt Management
- Student Loans
- Lending
- Embedded Finance
- Consumer Credit
website: https://www.payitoff.io
---
