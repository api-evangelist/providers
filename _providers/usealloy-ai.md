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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Alloy Robotics API documented at the developer docs site.
  name: Alloy API
  slug: alloy-api
- baseURL: https://aus.usealloy.ai
  baseurl_source: declared
  description: Alloy Robotics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Alloy Robotics API
  slug: usealloy-ai-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/usealloy-ai/rules/usealloy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/usealloy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/usealloy-ai/vocabulary/usealloy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usealloy-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usealloy-ai/conformance/usealloy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usealloy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usealloy-ai/llms/usealloy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usealloy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/usealloy-ai/well-known/usealloy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usealloy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usealloy-ai/hosts/usealloy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usealloy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usealloy-ai/vendors/usealloy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usealloy-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.usealloy.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.usealloy.ai/
- group: start
  title: ''
  type: Login
  url: https://aus.usealloy.ai/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alloyrobotics
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usealloy.ai/docs/agent-platform/getting-started
- group: auth
  href: https://artifacts.apis.io/usealloy-ai/security/usealloy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usealloy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usealloy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usealloy.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.usealloy.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usealloy.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usealloy.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.usealloy.ai/contact
coverage:
  checked: '2026-11-28'
  detail: Docs site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.usealloy.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Alloy Robotics provides an AI‑powered robotics engineering platform that automates mission analysis, data capture, and reporting for autonomous fleets. Their suite includes the RoboE‑Bench benchmark, an MCP for integrating large language models, and Alloy Storage for native data capture. The service helps engineers diagnose issues, generate reports, and accelerate development across use cases such as validation, field support, and control engineering.
image: https://www.usealloy.ai/site-assets/home-og.jpg
layout: provider
modified: '2026-11-27'
name: Alloy Robotics
nav: Providers
network: true
overview: 'Alloy Robotics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Robotics, Platform, Engineering, and Automation.


  The Alloy Robotics catalog on APIs.io includes 1 Spectral governance ruleset.


  Alloy Robotics'' developer surface includes getting-started guide, documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Alloy Robotics API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: usealloy-ai-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 28.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alloy Robotics Domain Security
  slug: usealloy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: usealloy-ai
tags:
- Artificial Intelligence
- Robotics
- Platform
- Engineering
- Automation
website: https://usealloy.ai/
---
