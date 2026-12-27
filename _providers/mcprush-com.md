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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for MCP servers and skills as documented
  name: Mcprush API
  slug: mcprush-api
- description: 'Mcprush API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mcprush API
  slug: mcprush-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/mcprush-com/plans/mcprush-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcprush-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcprush-com/rules/mcprush-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcprush-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcprush-com/vocabulary/mcprush-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcprush-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/mcprush-com/cli/mcprush-com-cli.yml
  title: ''
  type: CLI
  url: cli/mcprush-com-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://mcprush.com/trust
- group: design
  href: https://artifacts.apis.io/mcprush-com/conformance/mcprush-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcprush-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcprush-com/llms/mcprush-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcprush-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mcprush-com/well-known/mcprush-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcprush-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mcprush-com/well-known/mcprush-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcprush-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcprush-com/hosts/mcprush-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcprush-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcprush-com/vendors/mcprush-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcprush-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/mcprush-com/packages/mcprush-com-packages.yml
  title: ''
  type: SDKs
  url: packages/mcprush-com-packages.yml
- group: build
  href: https://artifacts.apis.io/mcprush-com/packages/mcprush-com-packages.yml
  title: ''
  type: Packages
  url: packages/mcprush-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://mcprush.com/trust
- group: start
  title: ''
  type: Login
  url: https://mcprush.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mcprush
- group: auth
  href: https://artifacts.apis.io/mcprush-com/security/mcprush-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcprush-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcprush-com/security/mcprush-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcprush-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcprush.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mcprush.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mcprush.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcprush.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcprush.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://mcprush.com/blog
- group: company
  title: ''
  type: About
  url: https://mcprush.com/about
- group: operate
  title: ''
  type: Contact
  url: https://mcprush.com/contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mcprush/mcprush-grok-plugin
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://mcprush.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Mcprush is a marketplace for MCP (Model Context Protocol) servers and agent skills, enabling developers to discover, publish, host, and monetize AI tools. The platform offers a catalog of free and paid MCP servers and skills, integrated billing via Stripe, weekly payouts, and comprehensive scanning for security and compliance. It provides documentation, CLI tools, and a developer portal to install, manage, and connect these tools to AI applications.
image: https://mcprush.com/assets/og.png?v=39951ec48d
layout: provider
modified: '2026-11-18'
name: Mcprush
nav: Providers
network: true
overview: 'Mcprush is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Artificial Intelligence, MCP, Tools, and Monetization.


  The Mcprush catalog on APIs.io includes 1 Spectral governance ruleset.


  Mcprush''s developer surface includes CLI, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Mcprush Plans Pricing
  plan_count: 3
  slug: mcprush-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Mcprush API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: mcprush-com-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 35.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 11.3
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 38.0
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcprush-com/mcprush-com-2026-12-08T230457.png
security:
- kind: domain-security
  name: Mcprush Domain Security
  slug: mcprush-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mcprush Vulnerability Disclosure
  slug: mcprush-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mcprush-com
tags:
- Marketplace
- Artificial Intelligence
- MCP
- Tools
- Monetization
website: https://mcprush.com/
---
