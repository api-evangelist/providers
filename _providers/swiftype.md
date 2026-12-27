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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing Swiftype search engines, indexing documents, controlling the web crawler and domains, running search and autocomplete queries, and retrieving query/click analytics. Authenticated
  name: Swiftype Site Search API
  slug: swiftype-site-search-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://swiftype.com/press
- group: company
  title: ''
  type: Website
  url: https://swiftype.com
- group: other
  title: Elastic
  type: ParentCompany
  url: https://apis.io/providers/elastic/
- group: auth
  href: https://artifacts.apis.io/swiftype/security/swiftype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftype-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://swiftype.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://swiftype.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://swiftype.com/documentation/site-search/overview
- group: operate
  title: ''
  type: Support
  url: https://discuss.elastic.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elastic
- group: operate
  title: ''
  type: StatusPage
  url: https://www.swiftypestatus.com/
- group: auth
  href: https://artifacts.apis.io/swiftype/authentication/swiftype-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swiftype-authentication.yml
- group: design
  href: https://artifacts.apis.io/swiftype/conventions/swiftype-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swiftype-conventions.yml
- group: operate
  href: https://artifacts.apis.io/swiftype/rate-limits/swiftype-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swiftype-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/swiftype/lifecycle/swiftype-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swiftype-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swiftype/conformance/swiftype-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swiftype-conformance.yml
- group: build
  href: https://artifacts.apis.io/swiftype/packages/swiftype-packages.yml
  title: ''
  type: Packages
  url: packages/swiftype-packages.yml
- group: build
  href: https://artifacts.apis.io/swiftype/packages/swiftype-packages.yml
  title: ''
  type: SDKs
  url: packages/swiftype-packages.yml
- group: agent
  href: https://artifacts.apis.io/swiftype/mcp/swiftype-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/swiftype-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swiftype/llms/swiftype-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftype-llms.txt
created: '2026-07-17'
description: Swiftype is a hosted site-search and app-search platform founded in 2012, backed by Andreessen Horowitz (a16z) and DCVC, and acquired by Elastic in 2017 where it now operates as Elastic Site Search. Swiftype gives websites and applications relevance-tuned full-text search, autocomplete, a managed web crawler, document indexing, result ranking/weighting controls, synonyms, and query and click analytics. Developers integrate through the Site Search REST API at https://search-api.swiftype.com/api/v1/ using a private auth_token for full read/write access or a public engine_key for read-only client-side search, with official client libraries for PHP, Python, Node.js, and Ruby published under the Elastic GitHub organization.
image: https://swiftype.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 10 tools listed. A candidate, not confirmed as published by the provider.
  name: Swiftype MCP Server
  slug: swiftype-site-search
modified: '2026-10-06'
name: Swiftype
nav: Providers
network: true
overview: 'Swiftype is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Search, Site Search, App Search, Full-Text Search, and Autocomplete.


  Swiftype''s developer surface includes engineering blog, documentation, API reference, support, authentication, and 14 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 0
  name: Swiftype Rate Limits
  slug: swiftype-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 20.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 20.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiftype/swiftype-2026-09-02T161401.png
security:
- kind: authentication
  name: Swiftype Authentication
  slug: swiftype-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Swiftype Domain Security
  slug: swiftype-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftype
tags:
- Search
- Site Search
- App Search
- Full-Text Search
- Autocomplete
- Web Crawler
- Analytics
- Developer Tools
- Elastic
website: https://swiftype.com
---
