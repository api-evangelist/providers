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
- group: auth
  href: https://artifacts.apis.io/getinsured/security/getinsured-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getinsured-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://company.getinsured.com/
- group: company
  title: ''
  type: Blog
  url: https://company.getinsured.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://company.getinsured.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://company.getinsured.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://company.getinsured.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/getinsured/llms/getinsured-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getinsured-llms.txt
created: '2026-07-17'
description: GetInsured (Vimo, Inc.) is a SaaS technology provider for public-sector healthcare that powers state-based health insurance marketplaces (SBMs). Its platform handles eligibility and enrollment, plan shopping and comparison, and consumer-assistance contact-center operations for state ACA exchanges. GetInsured powers ten state marketplaces (including Idaho, Illinois, Minnesota, Nevada, New Jersey, New Mexico, Pennsylvania, Georgia, Virginia, and Oregon, with Oregon launching in 2027) and supported the migration of roughly 4.5 million people off Healthcare.gov. It sells to state governments, insurance carriers, agents/brokers, and enrollment assisters. GetInsured does not publish a public self-serve developer portal or API; integrations are delivered under contract. Backed by Bessemer Venture Partners. This profile was enriched by the API Evangelist pipeline.
image: https://company.getinsured.com/wp-content/uploads/2021/10/GetInsured-By-Vimo-white.png
layout: provider
modified: '2026-07-19'
name: GetInsured
nav: Providers
network: true
overview: 'GetInsured is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, Government, and Insurance.


  GetInsured''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 16.6
      score: 4.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.65
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getinsured/getinsured-2026-07-25T215735.png
security:
- kind: domain-security
  name: GetInsured Domain Security
  slug: getinsured-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getinsured
tags:
- Company
- Healthcare
- Health Insurance
- Government
- Insurance
- Marketplace
- ACA
- Software-as-a-Service
- Enrollment
website: https://company.getinsured.com/
---
