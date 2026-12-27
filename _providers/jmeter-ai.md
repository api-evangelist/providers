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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for JMeter AI platform providing AI‑powered plugins and tools for Apache JMeter.
  name: JMeter AI API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/jmeter-ai/llms/jmeter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jmeter-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/jmeter-ai/hosts/jmeter-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jmeter-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jmeter-ai/vendors/jmeter-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jmeter-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QAInsights
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.jmeter.ai/releases
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jmeter.ai/reference/mail
- group: auth
  href: https://artifacts.apis.io/jmeter-ai/security/jmeter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jmeter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jmeter.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jmeter.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://jmeter.ai/quickstart/
created: '2026-11-12'
description: JMeter.AI provides AI‑powered plugins, tools, and learning resources for Apache JMeter, enabling autonomous test‑plan generation, intelligent diagnostics, and performance‑engineering automation. Built by QAInsights, it offers products like Feather Wand, Super Key, Prism and more, supporting Apache JMeter 5.6.3+ on Java 17+. The platform integrates with multiple LLM providers and offers a documentation hub, calculators, and an academy for performance engineers.
image: https://jmeter.ai/og.png
layout: provider
modified: '2026-11-12'
name: JMeter.AI
nav: Providers
network: true
overview: 'JMeter.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Performance, Artificial Intelligence, Apache-JMeter, Plugins, and Automation.


  JMeter.AI''s developer surface includes changelog, API reference, documentation, getting-started guide, and 6 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jmeter-ai/jmeter-ai-2026-12-08T221901.png
security:
- kind: domain-security
  name: JMeter.AI Domain Security
  slug: jmeter-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: jmeter-ai
tags:
- Performance
- Artificial Intelligence
- Apache-JMeter
- Plugins
- Automation
website: https://jmeter.ai/
---
