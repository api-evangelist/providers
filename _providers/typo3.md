---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: TYPO3 Agentic Access
  operation_count: 23
  slug: typo3-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- description: The TYPO3 Headless extension provides a JSON API for delivering page content, navigation structures, layouts, and media to decoupled frontend applications. Responds with JSON when the Accept header is
  name: TYPO3 Headless JSON Content API
  slug: headless-json-api
- description: The sourcebroker/t3api extension provides an easy-to-configure REST API layer for TYPO3 Extbase models. APIs are configured with PHP annotations on classes, properties, and methods, with partial suppo
  name: TYPO3 REST API Extension (t3api)
  slug: extension-rest-api
- baseURL: https://example.typo3.org
  baseurl_source: declared
  description: The Cache API from TYPO3 — 2 operation(s) for cache.
  name: TYPO3 Cache API
  slug: typo3-cache-api
- baseURL: https://example.typo3.org
  baseurl_source: declared
  description: The Major API from TYPO3 — 9 operation(s) for major.
  name: TYPO3 Major API
  slug: typo3-major-api
- baseURL: https://example.typo3.org
  baseurl_source: declared
  description: The Release API from TYPO3 — 4 operation(s) for release.
  name: TYPO3 Release API
  slug: typo3-release-api
- baseURL: https://example.typo3.org
  baseurl_source: declared
  description: The sitepackage API from TYPO3 — 1 operation(s) for sitepackage.
  name: TYPO3 Sitepackage API
  slug: typo3-sitepackage-api
artifact_total: 19
collections:
- collection_type: open
  name: get.typo3.org Cache API
  slug: open-typo3-cache-api
- collection_type: open
  name: get.typo3.org Cache Major API
  slug: open-typo3-major-api
- collection_type: open
  name: get.typo3.org Cache Release API
  slug: open-typo3-release-api
- collection_type: open
  name: get.typo3.org Cache sitepackage API
  slug: open-typo3-sitepackage-api
common:
- group: other
  href: https://artifacts.apis.io/typo3/capabilities/typo3-capability-edges.yml
  title: TYPO3 Business Capability Map
  type: CapabilityMap
  url: capabilities/typo3-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/TYPO3-Headless/headless/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/TYPO3-Headless/headless/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/TYPO3-Headless/headless/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/TYPO3-Headless/headless/blob/master/CONTRIBUTING.rst
- group: commercial
  title: GPL-2.0
  type: License
  url: https://github.com/TYPO3-Headless/headless/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/typo3/agentic-access/typo3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/typo3-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/typo3/security/typo3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typo3-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/typo3/authentication/typo3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/typo3-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://typo3.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.typo3.org
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/TYPO3
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/typo3-gmbh
- group: company
  title: ''
  type: Blog
  url: https://typo3.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://typo3.com/typo3-cms/what-is-typo3/open-source/licenses
- group: operate
  title: ''
  type: StatusPage
  url: https://status.typo3.org
- group: other
  title: ''
  type: X
  url: https://twitter.com/typo3
- group: commercial
  href: https://artifacts.apis.io/typo3/plans/typo3-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typo3-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/typo3/rate-limits/typo3-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/typo3-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/typo3/finops/typo3-finops.yml
  title: ''
  type: FinOps
  url: finops/typo3-finops.yml
- group: agent
  title: MCP Server Source
  type: MCPServer
  url: https://github.com/hauptsacheNet/typo3-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/typo3/dev-companion
created: '2026-06-13'
description: TYPO3 is an open-source enterprise PHP content management system providing REST APIs via the TYPO3 Headless extension and get.typo3.org release API for managing pages, content elements, media, navigation, and site configuration. The headless JSON content API delivers structured page and content data to decoupled frontend applications such as PWAs and SPAs.
finops:
- has_sources: false
  method: generated
  name: TYPO3 Finops
  primary_unit: ''
  service_category: ''
  slug: typo3-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/typo3.png
jsonld:
- class_count: 10
  name: Typo3 Context
  property_count: 4
  slug: typo3-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server Source
  slug: mcp-server-source
modified: '2026-09-19'
name: TYPO3
nav: Providers
network: true
overview: 'TYPO3 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cache API, Major API, Release API, and 3 more. Tagged areas include CMS, Content Management, Enterprise, PHP, and Headless.


  The TYPO3 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TYPO3''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: TYPO3 Plans Pricing
  plan_count: 3
  slug: typo3-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: TYPO3 Rate Limits
  slug: typo3-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: TYPO3 API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: typo3-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: base
      contribution: 2.79
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 48.5
    developer_ergonomics: 41.2
    discoverability: 71.7
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 65.0
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/typo3/typo3-2026-06-20T195907.png
security:
- kind: authentication
  name: TYPO3 Authentication
  slug: typo3-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TYPO3 Domain Security
  slug: typo3-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: typo3
tags:
- CMS
- Content Management
- Enterprise
- PHP
- Headless
- JSON:API
- Open Source
- Headless CMS
website: https://typo3.org
---
