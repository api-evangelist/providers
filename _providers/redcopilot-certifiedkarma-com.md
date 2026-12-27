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
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.certifiedkarma.com
  baseurl_source: declared
  description: RedCopilot API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: RedCopilot API
  slug: redcopilot-certifiedkarma-com-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/rate-limits/redcopilot-certifiedkarma-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redcopilot-certifiedkarma-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/plans/redcopilot-certifiedkarma-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redcopilot-certifiedkarma-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/rules/redcopilot-certifiedkarma-com-rules.yml
  title: ''
  type: Spectral
  url: rules/redcopilot-certifiedkarma-com-rules.yml
- group: design
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/json-ld/redcopilot-certifiedkarma-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redcopilot-certifiedkarma-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/vocabulary/redcopilot-certifiedkarma-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redcopilot-certifiedkarma-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/data-model/redcopilot-certifiedkarma-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redcopilot-certifiedkarma-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/authentication/redcopilot-certifiedkarma-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redcopilot-certifiedkarma-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/conformance/redcopilot-certifiedkarma-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redcopilot-certifiedkarma-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/llms/redcopilot-certifiedkarma-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redcopilot-certifiedkarma-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/well-known/redcopilot-certifiedkarma-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redcopilot-certifiedkarma-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/hosts/redcopilot-certifiedkarma-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redcopilot-certifiedkarma-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/vendors/redcopilot-certifiedkarma-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redcopilot-certifiedkarma-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redcopilot.certifiedkarma.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redcopilot.certifiedkarma.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://redcopilot.certifiedkarma.com/r/developers/
- group: company
  title: ''
  type: Blog
  url: https://redcopilot.certifiedkarma.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://redcopilot.certifiedkarma.com/reddit-mcp
- group: auth
  href: https://artifacts.apis.io/redcopilot-certifiedkarma-com/security/redcopilot-certifiedkarma-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redcopilot-certifiedkarma-com-domain-security.yml
- group: company
  href: https://redcopilot.certifiedkarma.com/
  title: ''
  type: Website
  url: https://redcopilot.certifiedkarma.com/?utm_source=apisio&utm_medium=directory
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.certifiedkarma.com/mcp
  - status: 200
    url: https://redcopilot.certifiedkarma.com/?utm_source=apisio&utm_medium=directory
  reason: partner-login
  state: gated
created: '2026-12-23'
description: RedCopilot is an AI‑powered chat service that provides live Reddit marketing insights. It surfaces trending posts, subreddit activity, user history and rules, and offers an MCP server that AI apps like Claude, ChatGPT and Cursor can query without needing a Reddit API key. The service is offered by Certified Karma and includes free and paid plans.
image: https://redcopilot.certifiedkarma.com/og.jpg
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: redcopilot-certifiedkarma-com-post-mcp-request
jsonld:
- class_count: 1
  name: Redcopilot Certifiedkarma Com Context
  property_count: 4
  slug: redcopilot-certifiedkarma-com-context
layout: provider
modified: '2026-12-23'
name: RedCopilot
nav: Providers
network: true
overview: 'RedCopilot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reddit, Marketing, AI Chat, Team, and Software-as-a-Service.


  The RedCopilot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RedCopilot''s developer surface includes authentication, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: RedCopilot Plans Pricing
  plan_count: 3
  slug: redcopilot-certifiedkarma-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: RedCopilot Rate Limits
  slug: redcopilot-certifiedkarma-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: RedCopilot API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: redcopilot-certifiedkarma-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.77
  coverage:
    artifact_dirs: 19
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RedCopilot Authentication
  slug: redcopilot-certifiedkarma-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RedCopilot Domain Security
  slug: redcopilot-certifiedkarma-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: redcopilot-certifiedkarma-com
tags:
- Reddit
- Marketing
- AI Chat
- Team
- Software-as-a-Service
website: https://redcopilot.certifiedkarma.com/
---
