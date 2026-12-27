---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Scrapa Agentic Access
  operation_count: 21
  slug: scrapa-app-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.scrapa.app/v1
  baseurl_source: declared
  description: Read a list of URLs on our schedule instead of your connection. It is the same scrape, many times, polled or delivered to a webhook.
  name: Scrapa Batches API
  slug: scrapa-app-batches-api
- baseURL: https://api.scrapa.app/v1
  baseurl_source: declared
  description: Every URL a site lists, from its robots.txt, its sitemaps and the links on its page, without reading the pages.
  name: Scrapa Map API
  slug: scrapa-app-map-api
- baseURL: https://api.scrapa.app/v1
  baseurl_source: declared
  description: Read one page as markdown, HTML, text, links, a screenshot or a PDF, or price the call before making it.
  name: Scrapa Scrape API
  slug: scrapa-app-scrape-api
- baseURL: https://api.scrapa.app/v1
  baseurl_source: declared
  description: Ask the web a question and get ranked results back, read live off a real search front through a residential exit.
  name: Scrapa Search API
  slug: scrapa-app-search-api
- baseURL: https://api.scrapa.app/v1
  baseurl_source: declared
  description: Hold a real browser for minutes at a time and drive it yourself over CDP, with your own Playwright or Puppeteer.
  name: Scrapa Sessions API
  slug: scrapa-app-sessions-api
- baseURL: https://api.scrapa.app/v1
  baseurl_source: declared
  description: Credits spent this month, the balance on top of them, and the same split per key.
  name: Scrapa Usage API
  slug: scrapa-app-usage-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/scrapa-app/capabilities/scrapa-app-capability-edges.yml
  title: Scrapa Business Capability Map
  type: CapabilityMap
  url: capabilities/scrapa-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapa-app/agentic-access/scrapa-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapa-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scrapa-app/plans/scrapa-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapa-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrapa-app/rules/scrapa-app-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapa-app-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapa-app/json-ld/scrapa-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapa-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapa-app/vocabulary/scrapa-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapa-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrapa-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrapa-app/data-model/scrapa-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapa-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/scrapa-app/errors/scrapa-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapa-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapa-app/conformance/scrapa-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapa-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapa-app/llms/scrapa-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapa-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrapa-app/well-known/scrapa-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapa-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrapa-app/hosts/scrapa-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapa-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrapa-app/vendors/scrapa-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrapa-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scrapa-app/authentication/scrapa-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapa-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scrapa-app/security/scrapa-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapa-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapa.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrapa.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scrapa.app/api?lang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://scrapa.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapa.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapa.app/privacy
created: '2026-11-23'
description: Scrapa provides a web scraping service that returns the fetched page as markdown, HTML, text, links, screenshot, or PDF. Users can submit a URL and receive the content in various formats, perform web searches, or drive a real browser session via Playwright or Puppeteer. The platform offers tiered pricing, supports multiple languages, and includes API endpoints for scraping, searching, and browser automation, targeting developers needing reliable content extraction without building their own infrastructure.
image: https://scrapa.app/og/home.png
jsonld:
- class_count: 1
  name: Scrapa App Context
  property_count: 1
  slug: scrapa-app-context
layout: provider
modified: '2026-11-23'
name: Scrapa
nav: Providers
network: true
overview: 'Scrapa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Batches API, Map API, Scrape API, and 3 more. Tagged areas include Web Scraping, Automation, Data Extraction, and Software-as-a-Service.


  The Scrapa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scrapa''s developer surface includes authentication, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Scrapa Plans Pricing
  plan_count: 4
  slug: scrapa-app-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Scrapa API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: scrapa-app-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scrapa Authentication
  slug: scrapa-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scrapa Domain Security
  slug: scrapa-app-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: scrapa-app-create-and-retrieve-batch
  slug: scrapa-app-create-and-retrieve-batch
  url: https://artifacts.apis.io/scrapa-app/skills/scrapa-app-create-and-retrieve-batch.md
- name: scrapa-app-search-web
  slug: scrapa-app-search-web
  url: https://artifacts.apis.io/scrapa-app/skills/scrapa-app-search-web.md
slug: scrapa-app
tags:
- Web Scraping
- Automation
- Data Extraction
- Software-as-a-Service
website: https://scrapa.app/
---
