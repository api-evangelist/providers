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
  href: https://artifacts.apis.io/sphera/llms/sphera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sphera-llms.txt
- group: other
  href: https://artifacts.apis.io/sphera/hosts/sphera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sphera-hosts.yml
- group: other
  href: https://artifacts.apis.io/sphera/vendors/sphera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sphera-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sphera.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sphera.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://sphera.com/company/news/
- group: other
  title: ''
  type: Leadership
  url: https://sphera.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://sphera.com/resources/blog/psa-for-csrd-and-portfolio-strategy/
- group: auth
  href: https://artifacts.apis.io/sphera/security/sphera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sphera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sphera.com
- group: docs
  title: ''
  type: Documentation
  url: https://sphera.com/resources
- group: other
  title: ''
  type: Image
  url: https://sphera.com/wp-content/uploads/2023/11/Logo-2.png
- group: commercial
  href: https://artifacts.apis.io/sphera/terms/sphera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sphera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sphera/privacy/sphera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sphera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sphera/eligibility/sphera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sphera-eligibility.yml
coverage:
  checked: '2026-10-13'
  detail: Sphera's developer documentation is not publicly available; attempts to locate OpenAPI specs on api.sphera.com returned no response.
  evidence:
  - status: no-response
    url: https://api.sphera.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Sphera is a leading provider of integrated sustainability, safety, and risk management solutions. The company offers software, data, and consulting services focused on Environment, Health, Safety & Sustainability (EHS&S), Process Safety, and Product Stewardship. Its platform unifies risk, safety, and sustainability insights to help enterprises turn uncertainty into opportunity, supporting regulatory compliance, operational risk management, and sustainability reporting across multiple industries.
image: https://sphera.com/wp-content/uploads/2024/03/132-A-Quick-Guide-to-Spheras-2023.1-LCA-Databases-Update_1440.webp
layout: provider
modified: '2026-10-13'
name: Sphera
nav: Providers
network: true
overview: 'Sphera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Risk Management, Software, and Consulting.


  Sphera''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/sphera/sphera-2026-11-03T143636.png
security:
- kind: domain-security
  name: Sphera Domain Security
  slug: sphera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sphera
tags:
- Company
- Sustainability
- Risk Management
- Software
- Consulting
website: https://sphera.com
---
