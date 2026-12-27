---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Proxy provides ad intelligence APIs for Meta, Google, LinkedIn and TikTok, offering a free tier of 20 credits per day and paid plans for higher usage.
  name: Proxy API
  slug: proxy-api
- baseURL: https://mcp.useproxy.dev
  baseurl_source: declared
  description: Proxy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Proxy API
  slug: useproxy-dev-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/useproxy-dev/plans/useproxy-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/useproxy-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/useproxy-dev/rules/useproxy-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/useproxy-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/useproxy-dev/json-ld/useproxy-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useproxy-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/useproxy-dev/vocabulary/useproxy-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useproxy-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/useproxy-dev/data-model/useproxy-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useproxy-dev-data-model.yml
- group: start
  href: https://artifacts.apis.io/useproxy-dev/sandbox/useproxy-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/useproxy-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/useproxy-dev/authentication/useproxy-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useproxy-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/useproxy-dev/conformance/useproxy-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useproxy-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useproxy-dev/llms/useproxy-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useproxy-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/useproxy-dev/well-known/useproxy-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useproxy-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/useproxy-dev/hosts/useproxy-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useproxy-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/useproxy-dev/vendors/useproxy-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useproxy-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proxy-intell
- group: start
  title: ''
  type: GettingStarted
  url: https://useproxy.dev/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/useproxy-dev/security/useproxy-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useproxy-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useproxy.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://useproxy.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://useproxy.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://useproxy.dev/pricing
- group: operate
  title: ''
  type: Contact
  url: https://useproxy.dev/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useproxy.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useproxy.dev/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.useproxy.dev/mcp
  - status: 200
    url: https://useproxy.dev/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Proxy is an ad intelligence MCP server that pulls live competitor ads from Meta, Google, LinkedIn and TikTok into Claude and ChatGPT. It helps creative agencies and marketing teams research competitor campaigns quickly, offering a free tier of 20 credits per day and paid plans for higher usage.
image: https://useproxy.dev/og-image.png
json_schemas:
- name: GetSandboxResponse
  property_count: 4
  slug: useproxy-dev-get-sandbox-response
jsonld:
- class_count: 1
  name: Useproxy Dev Context
  property_count: 4
  slug: useproxy-dev-context
layout: provider
modified: '2026-11-27'
name: Proxy
nav: Providers
network: true
overview: 'Proxy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Marketing, MCP, and Proxy.


  The Proxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Proxy''s developer surface includes sandbox, authentication, getting-started guide, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Proxy Plans Pricing
  plan_count: 4
  slug: useproxy-dev-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Proxy API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: useproxy-dev-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 35.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Proxy Authentication
  slug: useproxy-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Proxy Domain Security
  slug: useproxy-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: useproxy-dev
tags:
- Advertising
- Artificial Intelligence
- Marketing
- MCP
- Proxy
website: https://useproxy.dev/
---
