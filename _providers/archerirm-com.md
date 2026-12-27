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
api_count: 1
apis:
- description: Archer provides a regulatory change management platform with an API referenced on the pricing page.
  name: Archer API
  slug: archer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/archerirm-com/llms/archerirm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archerirm-com-llms.txt
- group: other
  href: https://artifacts.apis.io/archerirm-com/hosts/archerirm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archerirm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/archerirm-com/vendors/archerirm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archerirm-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archerirm.com/company/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://community.archerirm.com/hc/en-us/p/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archerirm.com/company/privacy-statement
- group: auth
  href: https://artifacts.apis.io/archerirm-com/security/archerirm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archerirm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.archerirm.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.archerirm.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.archerirm.com/blog
- group: commercial
  href: https://artifacts.apis.io/archerirm-com/terms/archerirm-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archerirm-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archerirm-com/privacy/archerirm-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archerirm-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archerirm-com/eligibility/archerirm-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archerirm-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/archerirm-com/data-license/archerirm-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archerirm-com-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at api.archerirm.com despite probing common spec endpoints.
  evidence:
  - status: no-response
    url: https://api.archerirm.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Archer provides a comprehensive regulatory change management platform, offering solutions for risk, compliance, ESG, and AI governance. Their suite includes Archer Evolv, Evolv Foundation, and RMIS AI, serving enterprises across financial services, healthcare, utilities, and more. The platform unifies policy management, audit, third‑party risk, and operational resilience, delivering real‑time insights and automated compliance workflows to help organizations mitigate risk and meet regulatory requirements.
image: https://live-archerirm-production.pantheonsite.io/wp-content/uploads/2026/08/archer-evolv-dashboard.webp
layout: provider
modified: '2026-10-13'
name: Archer
nav: Providers
network: true
overview: 'Archer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Risk Management, Compliance, ESG, and AI Governance.


  Archer''s developer surface includes support, pricing, engineering blog, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 14.8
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
screenshot: https://apis.io/screenshots/archerirm-com/archerirm-com-2026-11-03T121106.png
security:
- kind: domain-security
  name: Archer Domain Security
  slug: archerirm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: archerirm-com
tags:
- Company
- Risk Management
- Compliance
- ESG
- AI Governance
- Enterprise
website: https://www.archerirm.com
---
