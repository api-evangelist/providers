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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: scrapewright Agentic Access
  operation_count: 13
  slug: scrapewright-app-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- description: The Crawl API from scrapewright — 1 operation(s) for crawl.
  name: scrapewright Crawl API
  slug: scrapewright-app-crawl-api
- description: The Credits API from scrapewright — 2 operation(s) for credits.
  name: scrapewright Credits API
  slug: scrapewright-app-credits-api
- description: The Demo API from scrapewright — 1 operation(s) for demo.
  name: scrapewright Demo API
  slug: scrapewright-app-demo-api
- description: The Detect API from scrapewright — 1 operation(s) for detect.
  name: scrapewright Detect API
  slug: scrapewright-app-detect-api
- description: The Extract API from scrapewright — 1 operation(s) for extract.
  name: scrapewright Extract API
  slug: scrapewright-app-extract-api
- description: The Health API from scrapewright — 1 operation(s) for health.
  name: scrapewright Health API
  slug: scrapewright-app-health-api
- description: The Jobs API from scrapewright — 3 operation(s) for jobs.
  name: scrapewright Jobs API
  slug: scrapewright-app-jobs-api
- description: The Signup API from scrapewright — 1 operation(s) for signup.
  name: scrapewright Signup API
  slug: scrapewright-app-signup-api
- description: The Usage API from scrapewright — 1 operation(s) for usage.
  name: scrapewright Usage API
  slug: scrapewright-app-usage-api
- description: The Webhooks API from scrapewright — 1 operation(s) for webhooks.
  name: scrapewright Webhooks API
  slug: scrapewright-app-webhooks-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/scrapewright-app/capabilities/scrapewright-app-capability-edges.yml
  title: scrapewright Business Capability Map
  type: CapabilityMap
  url: capabilities/scrapewright-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapewright-app/agentic-access/scrapewright-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapewright-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scrapewright-app/rules/scrapewright-app-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapewright-app-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapewright-app/json-ld/scrapewright-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapewright-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapewright-app/vocabulary/scrapewright-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapewright-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scrapewright-app/data-model/scrapewright-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapewright-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/scrapewright-app/errors/scrapewright-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapewright-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapewright-app/conformance/scrapewright-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapewright-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapewright-app/mcp/scrapewright-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrapewright-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/scrapewright-app/hosts/scrapewright-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapewright-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapewright.app/terms
- group: operate
  title: ''
  type: Support
  url: https://scrapewright.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapewright.app/privacy
- group: company
  title: ''
  type: Blog
  url: https://scrapewright.app/blog
- group: auth
  href: https://artifacts.apis.io/scrapewright-app/security/scrapewright-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapewright-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapewright.app/
created: '2026-11-23'
description: Scrapewright provides a web‑scraping service that turns any URL into a reusable scraper. Users submit a site URL, the platform analyses the page once with a language model to generate CSS selectors for product data, then stores the recipe. Subsequent calls render the scraper cost‑free, delivering structured product information such as title, price, brand, images and description. The service offers a free tier with 1,000 rows per month and paid plans for higher volumes. It includes an HTTP API, a Python client library, and an MCP server for agents, all open‑source under the MIT licence.
json_schemas:
- name: CheckoutRequest
  property_count: 1
  slug: scrapewright-app-checkout-request
- name: CrawlRequest
  property_count: 9
  slug: scrapewright-app-crawl-request
- name: DetectRequest
  property_count: 1
  slug: scrapewright-app-detect-request
- name: ExtractRequest
  property_count: 4
  slug: scrapewright-app-extract-request
- name: SignupRequest
  property_count: 1
  slug: scrapewright-app-signup-request
jsonld:
- class_count: 7
  name: Scrapewright App Context
  property_count: 17
  slug: scrapewright-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at scrapewright.app requiring an API key.
  name: scrapewright MCP Server
  slug: scrapewright-app-mcp-yml
modified: '2026-11-23'
name: scrapewright
nav: Providers
network: true
overview: 'scrapewright publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Crawl API, Credits API, Demo API, and 7 more. Tagged areas include Company, Web Scraping, Software-as-a-Service, Python, and Open Source.


  The scrapewright catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  scrapewright''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: scrapewright API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 1
  slug: scrapewright-app-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.2
    catalog_earned_first_party: 0.0
    catalog_gap: 62.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 52.3
    developer_ergonomics: 7.0
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: scrapewright Domain Security
  slug: scrapewright-app-domain-security
  summary_line: TLSv1.3
slug: scrapewright-app
tags:
- Company
- Web Scraping
- Software-as-a-Service
- Python
- Open Source
website: https://scrapewright.app/
---
