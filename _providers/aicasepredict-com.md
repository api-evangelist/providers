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
  href: https://artifacts.apis.io/aicasepredict-com/llms/aicasepredict-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aicasepredict-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aicasepredict-com/hosts/aicasepredict-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aicasepredict-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aicasepredict-com/vendors/aicasepredict-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aicasepredict-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-cases.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-cases.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://ai-cases.com/login/
- group: auth
  href: https://artifacts.apis.io/aicasepredict-com/security/aicasepredict-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aicasepredict-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-cases.com/
- group: commercial
  href: https://artifacts.apis.io/aicasepredict-com/terms/aicasepredict-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aicasepredict-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aicasepredict-com/privacy/aicasepredict-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aicasepredict-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aicasepredict-com/eligibility/aicasepredict-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aicasepredict-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aicasepredict-com/data-license/aicasepredict-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aicasepredict-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: The site offers AI use‑case guides but provides no public API documentation or contracts.
  evidence:
  - status: 200
    url: https://ai-cases.com/
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: AI Cases provides a comprehensive platform offering zero‑to‑hero guides and AI‑driven use‑case solutions across multiple industries such as retail, manufacturing, supply chain, banking, health, education, and insurance. The site showcases predictive models for demand forecasting, delivery time prediction, smart document processing, predictive maintenance, fraud detection, and many other applications, delivering measurable improvements in accuracy, efficiency, and cost savings.
layout: provider
modified: '2026-11-01'
name: AI Cases
nav: Providers
network: true
overview: AI Cases is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Predictive Analytics, Use Cases, and Industry Solutions.
random_paper: 5
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aicasepredict-com/aicasepredict-com-2026-12-08T092101.png
security:
- kind: domain-security
  name: AI Cases Domain Security
  slug: aicasepredict-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aicasepredict-com
tags:
- Artificial Intelligence
- Platform
- Predictive Analytics
- Use Cases
- Industry Solutions
website: https://ai-cases.com/
---
