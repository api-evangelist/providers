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
- description: COMSPOC provides API access to space situational awareness data, but no machine‑readable contract was found.
  name: COMSPOC API
  slug: comspoc-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/comspoc/llms/comspoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comspoc-llms.txt
- group: other
  href: https://artifacts.apis.io/comspoc/hosts/comspoc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comspoc-hosts.yml
- group: auth
  href: https://artifacts.apis.io/comspoc/security/comspoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comspoc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comspoc.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comspoc.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comspoc.com/legal/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://comspoc.com/legal/cookie-policy
- group: commercial
  href: https://artifacts.apis.io/comspoc/terms/comspoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comspoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comspoc/privacy/comspoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comspoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comspoc/eligibility/comspoc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comspoc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/comspoc/data-license/comspoc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comspoc-data-license.yml
created: '2026-09-23'
description: COMSPOC provides commercial off‑the‑shelf software for Space Situational Awareness (SSA). Their platform includes SSASuite, a comprehensive space object catalog, and desktop products such as Spacebook for visualization, SEG for event simulation, and tools for threat assessment. COMSPOC also runs a research center advancing SSA standards and offers data downloads via APIs. The company focuses on delivering actionable space data to support operators, researchers, and policymakers.
image: https://comspoc.blob.core.windows.net/public/comspoc-og-home.jpg
layout: provider
modified: '2026-09-23'
name: COMSPOC
nav: Providers
network: true
overview: COMSPOC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, SSA, Software, and Data.
random_paper: 36
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/comspoc/comspoc-2026-10-11T103204.png
security:
- kind: domain-security
  name: COMSPOC Domain Security
  slug: comspoc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: comspoc
tags:
- Company
- Space
- SSA
- Software
- Data
- Research
website: https://comspoc.com/
---
