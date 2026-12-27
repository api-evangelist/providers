---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ProtoMap provides a real-time cross-repo API context platform for AI coding agents.
  name: ProtoMap API
  slug: protomap-api
- description: HoundDog.ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: HoundDog.ai API
  slug: hounddog-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/hounddog-ai/plans/hounddog-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hounddog-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hounddog-ai/rules/hounddog-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hounddog-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hounddog-ai/vocabulary/hounddog-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hounddog-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/hounddog-ai/cli/hounddog-ai-cli.yml
  title: ''
  type: CLI
  url: cli/hounddog-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/hounddog-ai/conformance/hounddog-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hounddog-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hounddog-ai/llms/hounddog-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hounddog-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hounddog-ai/hosts/hounddog-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hounddog-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hounddog-ai/vendors/hounddog-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hounddog-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hounddog.ai/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hounddog.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hounddog.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://hounddog.ai/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://hounddog.ai/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hounddogai
- group: company
  title: ''
  type: Blog
  url: https://hounddog.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hounddog.ai/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hounddog.ai/
- group: auth
  href: https://artifacts.apis.io/hounddog-ai/security/hounddog-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hounddog-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hounddog.ai/
created: '2026-12-03'
description: HoundDog.ai provides ProtoMap, a real-time cross-repo API context platform for AI coding agents, enabling safer, faster, and cheaper code changes. It offers privacy code scanning, data flow mapping, records of processing activities, and CI integrations to help engineering and data security teams minimize data leaks, ensure GDPR compliance, and automate privacy assessments across repositories.
image: https://hounddog.ai/media/og-hounddog.png
layout: provider
modified: '2026-12-03'
name: HoundDog.ai
nav: Providers
network: true
overview: 'HoundDog.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Privacy, Code Scanning, Dataflows, and Automation.


  The HoundDog.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  HoundDog.ai''s developer surface includes CLI, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: HoundDog.ai Plans Pricing
  plan_count: 4
  slug: hounddog-ai-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: HoundDog.ai API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: hounddog-ai-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 31.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hounddog-ai/hounddog-ai-2026-12-08T215133.png
security:
- kind: domain-security
  name: HoundDog.ai Domain Security
  slug: hounddog-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hounddog-ai
tags:
- Artificial Intelligence
- Privacy
- Code Scanning
- Dataflows
- Automation
website: https://hounddog.ai/
---
