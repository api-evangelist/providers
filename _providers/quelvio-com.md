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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Quelvio's memory and knowledge layer for AI agents
  name: Quelvio API
  slug: quelvio-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/quelvio-com/plans/quelvio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quelvio-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/quelvio-com/cli/quelvio-com-cli.yml
  title: ''
  type: CLI
  url: cli/quelvio-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://quelvio.com/trust
- group: design
  href: https://artifacts.apis.io/quelvio-com/conformance/quelvio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quelvio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quelvio-com/llms/quelvio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quelvio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/quelvio-com/hosts/quelvio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quelvio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quelvio-com/vendors/quelvio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quelvio-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quelvio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quelvio.com/privacy
- group: start
  title: ''
  type: Login
  url: https://enterprise.quelvio.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://quelvio.com/blog
- group: auth
  href: https://artifacts.apis.io/quelvio-com/security/quelvio-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quelvio-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quelvio-com/security/quelvio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quelvio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quelvio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://quelvio.com/docs/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://quelvio.com/docs/tools
- group: docs
  title: ''
  type: Documentation
  url: https://quelvio.com/docs/cli
- group: docs
  title: ''
  type: Documentation
  url: https://quelvio.com/docs/assistants
- group: commercial
  title: ''
  type: Pricing
  url: https://quelvio.com/pricing
- group: auth
  title: ''
  type: Trust
  url: https://quelvio.com/trust
coverage:
  checked: '2026-11-22'
  detail: Documentation at https://quelvio.com/docs/mcp provides HTML only, no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://quelvio.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quelvio provides a memory and knowledge layer for AI agents, enabling them to recall and reference what people have told them and what documents contain, with source attribution and timestamps. Operated by Rolle Ltd, a registered company in England and Wales, Quelvio offers tools for agents to push, deploy, and retrieve contextual information, ensuring accurate and traceable AI interactions.
image: https://quelvio.com/og-image.png
layout: provider
modified: '2026-11-22'
name: Quelvio
nav: Providers
network: true
overview: 'Quelvio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Knowledge, and Agents.


  Quelvio''s developer surface includes CLI, engineering blog, documentation, pricing, and 16 more developer resources.'
plans:
- name: Quelvio Plans Pricing
  plan_count: 6
  slug: quelvio-com-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 27.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quelvio Domain Security
  slug: quelvio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Quelvio Trust Center
  slug: quelvio-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: quelvio-com
tags:
- Company
- Artificial Intelligence
- Memory
- Knowledge
- Agents
website: https://quelvio.com/
---
