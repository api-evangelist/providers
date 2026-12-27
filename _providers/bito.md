---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 8
asyncapis:
- description: ''
  name: Bito Webhooks
  slug: bito-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/bito/plans/bito-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bito-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bito/asyncapi/bito-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bito-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/bito/changelog/bito-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bito-changelog.yml
- group: design
  href: https://artifacts.apis.io/bito/conformance/bito-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bito-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bito/llms/bito-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bito-llms.txt
- group: agent
  href: https://artifacts.apis.io/bito/well-known/bito-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bito-well-known.yml
- group: other
  href: https://artifacts.apis.io/bito/hosts/bito-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bito-hosts.yml
- group: other
  href: https://artifacts.apis.io/bito/vendors/bito-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bito-vendors.yml
- group: build
  href: https://artifacts.apis.io/bito/packages/bito-packages.yml
  title: ''
  type: SDKs
  url: packages/bito-packages.yml
- group: build
  href: https://artifacts.apis.io/bito/packages/bito-packages.yml
  title: ''
  type: Packages
  url: packages/bito-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bito.ai/
- group: auth
  title: ''
  type: Security
  url: https://bito.ai/enterprise/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bito.ai/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bito.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/bito/security/bito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bito-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bito.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bito.ai
- group: company
  title: ''
  type: Blog
  url: https://bito.ai/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gitbito
- group: commercial
  title: ''
  type: Pricing
  url: https://bito.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bito.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bito.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://status.bito.ai
- group: other
  href: https://artifacts.apis.io/bito/privacy/bito-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bito-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitbito/claude-plugins
coverage:
  checked: '2026-09-28'
  detail: Documentation at https://docs.bito.ai is rendered via Gitbook and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.bito.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: Bito.ai provides an AI model routing platform that helps developers select and integrate large language models like Claude, Code, Cursor, and Codex. Their suite includes context engineering, autonomous agents, design and scoping tools, grounded coding, and AI code review agents. Bito aims to reduce development costs by optimizing model selection and offering a unified interface for AI-powered software engineering tasks.
finops:
- has_sources: true
  method: derived
  name: Bito Finops
  primary_unit: seat
  service_category: ''
  slug: bito-finops
  template: false
image: https://bito.ai/wp-content/uploads/2026/08/Option-A-1-2-1.webp
jsonld:
- class_count: 57
  name: Bito Context
  property_count: 69
  slug: bito-context
layout: provider
modified: '2026-09-28'
name: Bito
nav: Providers
network: true
overview: 'Bito is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Software-as-a-Service, and Machine Learning.


  The Bito catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bito''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: Bito Plans Pricing
  plan_count: 9
  slug: bito-plans-pricing
- name: Bito Price Estimates
  plan_count: 0
  slug: bito-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Bito API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: bito-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 48.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.5
    catalog_earned_first_party: 12.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 53.2
    developer_ergonomics: 38.8
    discoverability: 55.4
    operational_transparency: 35.7
  previous_composite: 50.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bito/bito-2026-10-11T102416.png
security:
- kind: domain-security
  name: Bito Domain Security
  slug: bito-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: agents
  slug: bito-agents
  url: https://artifacts.apis.io/bito/skills/bito-agents.md
slug: bito
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Software-as-a-Service
- Machine Learning
website: https://bito.ai
---
