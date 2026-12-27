---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OAIO Agentic Access
  operation_count: 2
  slug: oaio-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://oaio.io
  baseurl_source: declared
  description: The Sentiment API from OAIO, for sentiment.
  name: OAIO Sentiment API
  slug: oaio-io-sentiment-api
- baseURL: https://oaio.io
  baseurl_source: declared
  description: The Tape API from OAIO, for tape.
  name: OAIO Tape API
  slug: oaio-io-tape-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/oaio-io/agentic-access/oaio-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oaio-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oaio-io/rate-limits/oaio-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oaio-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oaio-io/plans/oaio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oaio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/rules/oaio-io-rules.yml
  title: ''
  type: Spectral
  url: rules/oaio-io-rules.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/json-ld/oaio-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oaio-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/oaio-io/vocabulary/oaio-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oaio-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oaio-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/data-model/oaio-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oaio-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/components/oaio-io-components.yml
  title: ''
  type: Components
  url: components/oaio-io-components.yml
- group: operate
  href: https://artifacts.apis.io/oaio-io/changelog/oaio-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oaio-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/conventions/oaio-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oaio-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oaio-io/authentication/oaio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oaio-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/lifecycle/oaio-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oaio-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/errors/oaio-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oaio-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oaio-io/conformance/oaio-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oaio-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/oaio-io/overlays/oaio-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oaio-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/oaio-io/llms/oaio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oaio-io-llms.txt
- group: build
  href: https://artifacts.apis.io/oaio-io/mcp/oaio-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/oaio-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oaio-io/mcp/oaio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oaio-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oaio-io/well-known/oaio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oaio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oaio-io/hosts/oaio-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oaio-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/oaio-io/vendors/oaio-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oaio-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/oaio-io/packages/oaio-io-packages.yml
  title: ''
  type: SDKs
  url: packages/oaio-io-packages.yml
- group: build
  href: https://artifacts.apis.io/oaio-io/packages/oaio-io-packages.yml
  title: ''
  type: Packages
  url: packages/oaio-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/oaio-io/security/oaio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oaio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oaio.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oaio.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://oaio.io/methodology
- group: operate
  title: ''
  type: FAQ
  url: https://oaio.io/faq
- group: operate
  title: ''
  type: Support
  url: https://oaio.io/contact
- group: company
  title: ''
  type: Blog
  url: https://oaio.io/blog
- group: other
  title: ''
  type: RSSFeed
  url: https://oaio.io/rss.xml
- group: operate
  title: ''
  type: Roadmap
  url: https://oaio.io/roadmap
- group: company
  title: ''
  type: About
  url: https://oaio.io/about
- group: company
  title: ''
  type: Careers
  url: https://oaio.io/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oaio.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oaio.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://oaio.io/llms.txt
created: '2026-12-25'
description: 'OAIO (oaio.io) is an independent, free market sentiment app for stocks and crypto/Web3. For any covered asset it returns one score from 0 to 100 with a plain-language Fear & Greed verdict (Extreme Fear, Fear, Neutral, Greed, Extreme Greed) and a short explanation of the factors behind it: price momentum, market mood, RSI and trading volume. Crypto scores refresh every few minutes and stock scores after each market close. Developers get a free, keyless REST API for single-asset and multi-asset sentiment readings, CSV history downloads, self-updating gauge images, embeddable iframe widgets, and a remote Model Context Protocol server exposing the same live sentiment as tools for AI agents. OAIO is an information tool, not financial advice.'
image: https://oaio.io/og-image.jpg
json_schemas:
- name: Reading
  property_count: 14
  slug: oaio-io-reading
- name: Tape
  property_count: 1
  slug: oaio-io-tape
jsonld:
- class_count: 5
  name: Oaio Io Context
  property_count: 19
  slug: oaio-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server from OAIO, free and keyless, exposing live 0-100 stock and crypto sentiment as tools. Documented in https://oaio.io/llms.txt and listed in the official MCP Registry as io.gi
  name: OAIO MCP Server
  slug: oaio-mcp-server
modified: '2026-12-25'
name: OAIO
nav: Providers
network: true
overview: 'OAIO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Sentiment API and Tape API. Tagged areas include Company, Market Sentiment, Stocks, Cryptocurrency, and Fear and Greed Index.


  The OAIO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OAIO''s developer surface includes changelog, authentication, documentation, FAQ, support, engineering blog, and 32 more developer resources.'
plans:
- name: OAIO Plans Pricing
  plan_count: 1
  slug: oaio-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: OAIO Rate Limits
  slug: oaio-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: OAIO API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: oaio-io-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 47.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.78
  coverage:
    artifact_dirs: 29
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: OAIO Authentication
  slug: oaio-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OAIO Domain Security
  slug: oaio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: check-asset-sentiment
  slug: oaio-io-check-asset-sentiment
  url: https://artifacts.apis.io/oaio-io/skills/oaio-io-check-asset-sentiment.md
- name: compare-asset-sentiment
  slug: oaio-io-compare-asset-sentiment
  url: https://artifacts.apis.io/oaio-io/skills/oaio-io-compare-asset-sentiment.md
slug: oaio-io
tags:
- Company
- Market Sentiment
- Stocks
- Cryptocurrency
- Fear and Greed Index
- Financial Data
- MCP
website: https://oaio.io/
---
