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
- description: REST API Reference for the Cardamon public client API.
  name: Cardamon Public API
  slug: cardamon-public-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cardamon/llms/cardamon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardamon-llms.txt
- group: other
  href: https://artifacts.apis.io/cardamon/hosts/cardamon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardamon-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardamon/vendors/cardamon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardamon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardamon.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardamon.ai/legal/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cardamon.ai/
- group: auth
  href: https://artifacts.apis.io/cardamon/security/cardamon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardamon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardamon.ai/
coverage:
  checked: '2026-12-13'
  detail: Documentation pages are rendered HTML with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://docs.cardamon.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cardamon AI provides auditable AI agents that automate regulatory compliance tasks. Their platform helps organizations transform complex regulations into actionable obligations, offering products like Horizon Scanning, Obligation Mapping, Conduct Gap Analysis, and AI Regulation Search. By leveraging AI, Cardamon aims to reduce compliance time from months to minutes, ensuring transparency and auditability throughout the process.
image: https://cardamon.ai/assets/og/default-en.jpg
layout: provider
modified: '2026-12-13'
name: Cardamon
nav: Providers
network: true
overview: 'Cardamon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, RegTech, Artificial Intelligence, Regulatory Monitoring, and Obligation Mapping.


  Cardamon''s developer surface includes documentation and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cardamon Domain Security
  slug: cardamon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardamon
tags:
- Compliance
- RegTech
- Artificial Intelligence
- Regulatory Monitoring
- Obligation Mapping
- Gap Analysis
website: https://cardamon.ai/
---
