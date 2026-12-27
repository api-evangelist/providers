---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Hopmoen Agentic Access
  operation_count: 35
  slug: hopmoen-com-agentic-access
  summary_line: 35 operations · 4 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Analytics API from Hopmoen, for analytics.
  name: Hopmoen Analytics API
  slug: hopmoen-com-analytics-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Auth API from Hopmoen, for auth.
  name: Hopmoen Auth API
  slug: hopmoen-com-auth-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Brand API from Hopmoen, for brand.
  name: Hopmoen Brand API
  slug: hopmoen-com-brand-api
- baseURL: https://app.hopmoen.com
  baseurl_source: declared
  description: The Facets API from Hopmoen, for facets.
  name: Hopmoen Facets API
  slug: hopmoen-com-facets-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Favicon.ico API from Hopmoen, for favicon.ico.
  name: Hopmoen Favicon.ico API
  slug: hopmoen-com-favicon-ico-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Filters API from Hopmoen, for filters.
  name: Hopmoen Filters API
  slug: hopmoen-com-filters-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Health API from Hopmoen, for health.
  name: Hopmoen Health API
  slug: hopmoen-com-health-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Hopmoen API from Hopmoen, for hopmoen.
  name: Hopmoen Hopmoen API
  slug: hopmoen-com-hopmoen-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Keys API from Hopmoen, for keys.
  name: Hopmoen Keys API
  slug: hopmoen-com-keys-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Mcp API from Hopmoen, for mcp.
  name: Hopmoen MCP API
  slug: hopmoen-com-mcp-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Me API from Hopmoen, for me.
  name: Hopmoen Me API
  slug: hopmoen-com-me-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Openapi.json API from Hopmoen, for openapi.json.
  name: Hopmoen Openapi.json API
  slug: hopmoen-com-openapi-json-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The Privacy API from Hopmoen, for privacy.
  name: Hopmoen Privacy API
  slug: hopmoen-com-privacy-api
- baseURL: https://app.hopmoen.com
  baseurl_source: declared
  description: The Providers API from Hopmoen, for providers.
  name: Hopmoen Providers API
  slug: hopmoen-com-providers-api
- baseURL: https://app.hopmoen.com
  baseurl_source: declared
  description: The Stats API from Hopmoen, for stats.
  name: Hopmoen Stats API
  slug: hopmoen-com-stats-api
- baseURL: https://app.hopmoen.com/v1
  baseurl_source: declared
  description: The .well Known API from Hopmoen, for .well known.
  name: Hopmoen .well Known API
  slug: hopmoen-com-well-known-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/hopmoen-com/agentic-access/hopmoen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hopmoen-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hopmoen-com/rate-limits/hopmoen-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hopmoen-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hopmoen-com/rules/hopmoen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hopmoen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hopmoen-com/json-ld/hopmoen-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hopmoen-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hopmoen-com/vocabulary/hopmoen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hopmoen-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hopmoen-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hopmoen-com/data-model/hopmoen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hopmoen-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hopmoen-com/conventions/hopmoen-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hopmoen-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hopmoen-com/authentication/hopmoen-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hopmoen-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hopmoen-com/errors/hopmoen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hopmoen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hopmoen-com/conformance/hopmoen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hopmoen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hopmoen-com/llms/hopmoen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hopmoen-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hopmoen-com/mcp/hopmoen-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hopmoen-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/hopmoen-com/hosts/hopmoen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hopmoen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hopmoen-com/vendors/hopmoen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hopmoen-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://hopmoen.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://hopmoen.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.hopmoen.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://hopmoen.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://hopmoen.com/blog/
- group: auth
  href: https://artifacts.apis.io/hopmoen-com/security/hopmoen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopmoen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hopmoen.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hopmoen.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hopmoen.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://hopmoen.com/about/
- group: operate
  title: ''
  type: Support
  url: https://hopmoen.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hopmoen.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hopmoen.com/legal/terms/
created: '2026-12-06'
description: Hopmoen provides enriched US healthcare provider data sourced from the public NPPES file. It offers a searchable API and Managed Content Platform (MCP) that enable developers to query provider information, retrieve data dictionaries, and integrate healthcare records into applications. The service includes documentation, pricing information, and support resources, and is aimed at healthcare marketers, pharma, medtech sales, recruiters, payers, health‑tech startups, and AI training use cases.
image: https://hopmoen.com/og.png
jsonld:
- class_count: 2
  name: Hopmoen Com Context
  property_count: 4
  slug: hopmoen-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.hopmoen.com requiring an API key.
  name: Hopmoen MCP Server
  slug: hopmoen-com-mcp-yml
modified: '2026-12-06'
name: Hopmoen
nav: Providers
network: true
overview: 'Hopmoen publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Analytics API, Auth API, Brand API, and 13 more. Tagged areas include Company, Healthcare, Data, and MCP.


  The Hopmoen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hopmoen''s developer surface includes authentication, pricing, changelog, engineering blog, documentation, API reference, getting-started guide, and 21 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 1
  name: Hopmoen Rate Limits
  slug: hopmoen-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Hopmoen API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: hopmoen-com-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.38
  coverage:
    artifact_dirs: 24
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 44.7
    developer_ergonomics: 48.3
    discoverability: 66.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 18.8
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hopmoen-com/hopmoen-com-2026-12-08T215031.png
security:
- kind: authentication
  name: Hopmoen Authentication
  slug: hopmoen-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hopmoen Domain Security
  slug: hopmoen-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: hopmoen-com-list-and-get-provider
  slug: hopmoen-com-list-and-get-provider
  url: https://artifacts.apis.io/hopmoen-com/skills/hopmoen-com-list-and-get-provider.md
slug: hopmoen-com
tags:
- Company
- Healthcare
- Data
- MCP
website: https://hopmoen.com
---
