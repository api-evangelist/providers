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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/asleep/llms/asleep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asleep-llms.txt
- group: agent
  href: https://artifacts.apis.io/asleep/well-known/asleep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asleep-well-known.yml
- group: other
  href: https://artifacts.apis.io/asleep/hosts/asleep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asleep-hosts.yml
- group: other
  href: https://artifacts.apis.io/asleep/vendors/asleep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asleep-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asleepcompany.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asleepcompany.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://asleepcompany.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/asleep/security/asleep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asleep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asleepcompany.com
- group: commercial
  href: https://artifacts.apis.io/asleep/terms/asleep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asleep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asleep/privacy/asleep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asleep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asleep/eligibility/asleep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asleep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asleep/ai-preferences/asleep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asleep-ai-preferences.yml
created: '2026-09-26'
description: Asleep is a company identified in the API Evangelist harvest backlog. It appears to be a consumer sleep‑related brand offering products such as eyemasks and pillows via an e‑commerce site. No public API documentation or developer portal could be located despite searching the company’s website and related domains. The profile therefore reflects a lack of discoverable API resources.
layout: provider
modified: '2026-09-26'
name: Asleep
nav: Providers
network: true
overview: Asleep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep, E-Commerce, Consumer Goods, and Retail.
random_paper: 34
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/asleep/asleep-2026-10-11T100544.png
security:
- kind: domain-security
  name: Asleep Domain Security
  slug: asleep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asleep
tags:
- Company
- Sleep
- E-Commerce
- Consumer Goods
- Retail
website: https://asleepcompany.com
---
