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
  band: agent-aware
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
    operation_distinctiveness: false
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for MCP Marketplace allowing creators to list and manage MCP servers. Documentation at /docs.
  name: MCP Marketplace API
  slug: mcp-marketplace-api
- description: 'MCP Marketplace API as documented publicly: 45 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCP Marketplace API
  slug: mcp-marketplace-io-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/mcp-marketplace-io/rules/mcp-marketplace-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mcp-marketplace-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mcp-marketplace-io/vocabulary/mcp-marketplace-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcp-marketplace-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcp-marketplace-io/conformance/mcp-marketplace-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcp-marketplace-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcp-marketplace-io/llms/mcp-marketplace-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcp-marketplace-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcp-marketplace-io/well-known/mcp-marketplace-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcp-marketplace-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcp-marketplace-io/hosts/mcp-marketplace-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-marketplace-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcp-marketplace-io/vendors/mcp-marketplace-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcp-marketplace-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp-marketplace.io/terms
- group: auth
  title: ''
  type: Security
  url: https://mcp-marketplace.io/mcp-servers/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp-marketplace.io/privacy
- group: start
  title: ''
  type: Login
  url: https://mcp-marketplace.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://mcp-marketplace.io/docs
- group: company
  title: ''
  type: Blog
  url: https://mcp-marketplace.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp-marketplace.io/blog/claude-desktop-mcp-setup
- group: auth
  href: https://artifacts.apis.io/mcp-marketplace-io/security/mcp-marketplace-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-marketplace-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp-marketplace.io/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://mcp-marketplace.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MCP Marketplace is a curated, security‑first marketplace that lets AI assistants discover, install, and run a wide variety of AI tools and services, called MCP servers. It hosts thousands of community‑built plugins across categories such as developer tools, data analytics, productivity, communication, and finance. Each tool is security‑scanned, with ratings for stars, installs, and risk levels, enabling developers to safely extend AI capabilities without writing code.
image: https://mcp-marketplace.io/opengraph-image?c691ea79366cafb6
layout: provider
modified: '2026-11-18'
name: MCP Marketplace
nav: Providers
network: true
overview: 'MCP Marketplace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketplace, Tools, and Security.


  The MCP Marketplace catalog on APIs.io includes 1 Spectral governance ruleset.


  MCP Marketplace''s developer surface includes documentation, engineering blog, getting-started guide, and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: MCP Marketplace API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: mcp-marketplace-io-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 23.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 23.7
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcp-marketplace-io/mcp-marketplace-io-2026-12-08T230416.png
security:
- kind: domain-security
  name: MCP Marketplace Domain Security
  slug: mcp-marketplace-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcp-marketplace-io
tags:
- Company
- Artificial Intelligence
- Marketplace
- Tools
- Security
website: https://mcp-marketplace.io/
---
