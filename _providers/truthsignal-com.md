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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 18.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Truth Signal provides an MCP server for AI agents to check business reputation without authentication. Documentation is at the developer portal.
  name: Truth Signal API
  slug: truth-signal-api
- baseURL: https://truthsignal.com
  baseurl_source: declared
  description: Truth Signal API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Truth Signal API
  slug: truthsignal-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/truthsignal-com/plans/truthsignal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truthsignal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/truthsignal-com/rules/truthsignal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/truthsignal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/truthsignal-com/vocabulary/truthsignal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truthsignal-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/truthsignal-com/security/truthsignal-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/truthsignal-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/truthsignal-com/conformance/truthsignal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truthsignal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truthsignal-com/llms/truthsignal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truthsignal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/truthsignal-com/mcp/truthsignal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/truthsignal-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/truthsignal-com/well-known/truthsignal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truthsignal-com-security.txt
- group: agent
  href: https://artifacts.apis.io/truthsignal-com/well-known/truthsignal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truthsignal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/truthsignal-com/hosts/truthsignal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truthsignal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/truthsignal-com/vendors/truthsignal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truthsignal-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://truthsignal.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truthsignal
- group: auth
  href: https://artifacts.apis.io/truthsignal-com/security/truthsignal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truthsignal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truthsignal-com/security/truthsignal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truthsignal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truthsignal.com
- group: docs
  title: ''
  type: Documentation
  url: https://truthsignal.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truthsignal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truthsignal.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://truthsignal.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://truthsignal.com/plans
coverage:
  checked: '2026-12-13'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://truthsignal.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Truth Signal provides AI‑driven business credibility scores by aggregating public evidence such as company registers, reviews, domain history, email security, and breach data. Their platform offers free look‑ups for both humans and AI agents, delivering a truth score, legitimacy confidence, and detailed source citations for each business. The service aims to improve trust in online commerce and AI‑generated decisions.
image: https://truthsignal.com/media/og-home-1200.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at truthsignal.com.
  name: Truth Signal MCP Server
  slug: truthsignal-com-mcp-yml
modified: '2026-12-13'
name: Truth Signal
nav: Providers
network: true
overview: 'Truth Signal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Credibility, Business, and Data.


  The Truth Signal catalog on APIs.io includes 1 Spectral governance ruleset.


  Truth Signal''s developer surface includes documentation, pricing, and 19 more developer resources.'
plans:
- name: Truth Signal Plans Pricing
  plan_count: 3
  slug: truthsignal-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Truth Signal API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: truthsignal-com-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Truth Signal Domain Security
  slug: truthsignal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Truth Signal Vulnerability Disclosure
  slug: truthsignal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: truthsignal-com
tags:
- Company
- Artificial Intelligence
- Credibility
- Business
- Data
website: https://truthsignal.com
---
