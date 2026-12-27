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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Altwork API providing GraphQL endpoint and MCP services.
  name: Altwork API
  slug: altwork-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/altwork/llms/altwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altwork-llms.txt
- group: agent
  href: https://artifacts.apis.io/altwork/well-known/altwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altwork-well-known.yml
- group: other
  href: https://artifacts.apis.io/altwork/hosts/altwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altwork-hosts.yml
- group: other
  href: https://artifacts.apis.io/altwork/vendors/altwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/altwork-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altwork.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altwork.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://altwork.com/pages/press
- group: auth
  href: https://artifacts.apis.io/altwork/security/altwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altwork.com
- group: commercial
  href: https://artifacts.apis.io/altwork/terms/altwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altwork/privacy/altwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altwork/eligibility/altwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altwork-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/altwork/data-license/altwork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altwork-data-license.yml
created: '2026-09-24'
description: Altwork designs and sells high-end ergonomic workstations and accessories aimed at bio‑performance. Their flagship Signature Station integrates multiple monitors, laptop mounts, and accessories to promote comfort and productivity for professionals. The company emphasizes engineering precision, offering customizable setups and support from in‑house experts. Altwork’s website showcases product lines, technology insights, a blog, and comprehensive support resources.
image: http://altwork.com/cdn/shop/files/AW_Success_In_Zero_Gravity_X2_ce9434a2-8fa4-40d5-bbb0-d572274f7fc9.png?v=1782503280&width=2048
layout: provider
modified: '2026-09-24'
name: Altwork
nav: Providers
network: true
overview: Altwork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ergonomics, Workstations, Bio Performance, and E-Commerce.
random_paper: 12
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altwork/altwork-2026-11-03T120744.png
security:
- kind: domain-security
  name: Altwork Domain Security
  slug: altwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: altwork
tags:
- Company
- Ergonomics
- Workstations
- Bio Performance
- E-Commerce
website: https://altwork.com
---
