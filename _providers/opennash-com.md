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
- description: API documentation is behind a sign‑in page; no public contract was found.
  name: OpenNash API
  slug: opennash-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/opennash-com/llms/opennash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opennash-com-llms.txt
- group: other
  href: https://artifacts.apis.io/opennash-com/hosts/opennash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opennash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opennash-com/vendors/opennash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opennash-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opennash-com/security/opennash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opennash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opennash.com/
- group: docs
  title: ''
  type: Documentation
  url: https://opennash.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opennash.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opennash.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://opennash.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://opennash.com/ai-agent-pricing/
coverage:
  checked: '2026-11-20'
  detail: Docs require sign‑in and render only a JavaScript login shell, no machine‑readable spec is publicly available.
  evidence:
  - status: 200
    url: https://docs.opennash.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OpenNash is an AI-native services firm that helps enterprises deploy AI agents to automate real processes, modernize legacy systems, and provide 24/7 security. Their team includes engineers from Google, Meta, Snowflake, and Databricks, offering custom AI solutions, data pipelines, and secure AI deployment across industries.
image: https://opennash.com/images/brand/og-card.png
layout: provider
modified: '2026-11-19'
name: OpenNash
nav: Providers
network: true
overview: 'OpenNash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Services, Automation, and Security.


  OpenNash''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: OpenNash Domain Security
  slug: opennash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opennash-com
tags:
- Artificial Intelligence
- Enterprise
- Services
- Automation
- Security
- Company
website: https://opennash.com/
---
