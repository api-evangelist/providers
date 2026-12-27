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
- description: API reference for the Cellbyte platform providing pharmaceutical pricing and market access services.
  name: Cellbyte Platform API
  slug: cellbyte-platform-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.cellbyte.com/security
- group: agent
  href: https://artifacts.apis.io/cellbyte/llms/cellbyte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cellbyte-llms.txt
- group: other
  href: https://artifacts.apis.io/cellbyte/hosts/cellbyte-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellbyte-hosts.yml
- group: other
  href: https://artifacts.apis.io/cellbyte/vendors/cellbyte-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellbyte-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cellbyte.com/security
- group: auth
  href: https://artifacts.apis.io/cellbyte/security/cellbyte-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cellbyte-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cellbyte/security/cellbyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellbyte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cellbyte.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cellbyte.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cellbyte.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cellbyte.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.cellbyte.com/contact
- group: docs
  title: ''
  type: Documentation
  url: https://www.cellbyte.com/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cellbyte.com/book-a-demo
created: '2026-12-13'
description: Cellbyte is an AI-native platform and expert service provider focused on pharmaceutical pricing and market access. Founded in 2024 in Munich, Germany, the company leverages large language models and domain experts to transform weeks of manual research into actionable answers within minutes. It serves pricing and market access teams with data-driven insights, compliance support, and strategic recommendations, aiming to accelerate decision‑making in the pharma industry.
image: https://www.cellbyte.com/logo/cellbyte-black.png
layout: provider
modified: '2026-12-13'
name: Cellbyte
nav: Providers
network: true
overview: 'Cellbyte is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Pharmaceuticals, Pricing, and Market Access.


  Cellbyte''s developer surface includes engineering blog, support, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    base: 19.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.18
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 20.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cellbyte Domain Security
  slug: cellbyte-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cellbyte Trust Center
  slug: cellbyte-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: cellbyte
tags:
- Company
- Artificial Intelligence
- Pharmaceuticals
- Pricing
- Market Access
website: https://www.cellbyte.com/
---
