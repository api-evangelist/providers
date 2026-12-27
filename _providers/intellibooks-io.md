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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/intellibooks-io/llms/intellibooks-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intellibooks-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/intellibooks-io/well-known/intellibooks-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intellibooks-io-security.txt
- group: agent
  href: https://artifacts.apis.io/intellibooks-io/well-known/intellibooks-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intellibooks-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/intellibooks-io/hosts/intellibooks-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intellibooks-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/intellibooks-io/vendors/intellibooks-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intellibooks-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/intellibooks-io/security/intellibooks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellibooks-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intellibooks.io
- group: docs
  title: ''
  type: APIReference
  url: https://www.intellibooks.io/mcp
- group: operate
  title: ''
  type: Support
  url: https://www.intellibooks.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intellibooks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intellibooks.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intellibooks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intellibooks.io/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/intellibooks/workspace
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://intellibooks.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: IntelliBooks Studio provides an enterprise platform enabling AI agents to integrate with real systems, extract data, and automate actions within a secure boundary. The platform offers a control plane for departments, supports cloud or on‑prem deployments, and includes tools for building, shipping, and governing AI agents across use‑cases such as restaurant POS, banking, and data lakehouses. It emphasizes human approval workflows, compliance, and extensibility via MCP standards, aiming to transform chatbot limitations into actionable enterprise solutions.
image: https://www.intellibooks.io/opengraph-image?881d313a3b701c49
layout: provider
modified: '2026-11-22'
name: Intellibooks Studio
nav: Providers
network: true
overview: 'Intellibooks Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Platform, and Automation.


  Intellibooks Studio''s developer surface includes API reference, support, pricing, and 11 more developer resources.'
plans:
- name: Intellibooks Studio Plans Pricing
  plan_count: 0
  slug: intellibooks-io-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellibooks-io/intellibooks-io-2026-12-08T220909.png
security:
- kind: domain-security
  name: Intellibooks Studio Domain Security
  slug: intellibooks-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: intellibooks-io
tags:
- Company
- Artificial Intelligence
- Enterprise
- Platform
- Automation
website: https://www.intellibooks.io
---
