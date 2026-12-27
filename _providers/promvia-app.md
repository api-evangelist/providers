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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Promvia AI API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Promvia AI API
  slug: promvia-app-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/promvia-app/plans/promvia-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promvia-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promvia-app/rules/promvia-app-rules.yml
  title: ''
  type: Spectral
  url: rules/promvia-app-rules.yml
- group: design
  href: https://artifacts.apis.io/promvia-app/vocabulary/promvia-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promvia-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/promvia-app/conformance/promvia-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promvia-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promvia-app/llms/promvia-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promvia-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/promvia-app/mcp/promvia-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promvia-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/promvia-app/well-known/promvia-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promvia-app-security.txt
- group: agent
  href: https://artifacts.apis.io/promvia-app/well-known/promvia-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promvia-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/promvia-app/hosts/promvia-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promvia-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/promvia-app/vendors/promvia-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promvia-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promvia.app/terms
- group: operate
  title: ''
  type: Support
  url: https://promvia.app/help
- group: auth
  title: ''
  type: Security
  url: https://promvia.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promvia.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://promvia.app/pricing
- group: start
  title: ''
  type: Login
  url: https://promvia.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://promvia.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://promvia.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://promvia.app/developers
- group: auth
  href: https://artifacts.apis.io/promvia-app/security/promvia-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/promvia-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/promvia-app/security/promvia-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/promvia-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/promvia-app/security/promvia-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promvia-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promvia.app/
coverage:
  checked: '2026-11-22'
  detail: The developer portal provides only HTML documentation without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://promvia.app/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Promvia AI is an AI visibility tool created by Atlaven. It monitors how major AI assistants answer brand‑related questions, records brand mentions, source citations, and traffic from direct AI responses. The service offers paid plans with expanded model support and provides transparent methodology, rate metrics, and a public AI Source Index. It is distinct from similarly named companies and focuses on brand visibility across ChatGPT, Perplexity, Claude, Google AI Overviews, Google AI Mode, and optionally Gemini and Grok.
image: https://promvia.app/opengraph-image/en
layout: provider
mcp_servers:
- description: Remote MCP server at promvia.app requiring an API key.
  name: Promvia AI MCP Server
  slug: promvia-app-mcp-yml
modified: '2026-11-22'
name: Promvia AI
nav: Providers
network: true
overview: 'Promvia AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visibility, Analytics, Brands, and Marketing.


  The Promvia AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Promvia AI''s developer surface includes support, pricing, changelog, engineering blog, API reference, and 18 more developer resources.'
plans:
- name: Promvia AI Plans Pricing
  plan_count: 5
  slug: promvia-app-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Promvia AI API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: promvia-app-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 32.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 14.0
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Promvia AI Domain Security
  slug: promvia-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Promvia AI Vulnerability Disclosure
  slug: promvia-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Promvia AI Trust Center
  slug: promvia-app-trust-center
  summary_line: trust center published
slug: promvia-app
tags:
- Artificial Intelligence
- Visibility
- Analytics
- Brands
- Marketing
- Company
website: https://promvia.app/
---
