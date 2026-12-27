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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://scrape.usesieve.com/api
  baseurl_source: declared
  description: REST API for running AI web scrapes, retrieving scrape results and messages, creating and managing change monitors and their runs, and checking account credits, authenticated with an API key generated
  name: sieve API
  slug: sieve-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/usesieve-com/plans/usesieve-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usesieve-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usesieve-com/rules/usesieve-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usesieve-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usesieve-com/json-ld/usesieve-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usesieve-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usesieve-com/vocabulary/usesieve-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usesieve-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usesieve-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usesieve-com/data-model/usesieve-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usesieve-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usesieve-com/components/usesieve-com-components.yml
  title: ''
  type: Components
  url: components/usesieve-com-components.yml
- group: design
  href: https://artifacts.apis.io/usesieve-com/conventions/usesieve-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usesieve-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/usesieve-com/authentication/usesieve-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usesieve-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/usesieve-com/errors/usesieve-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usesieve-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usesieve-com/conformance/usesieve-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usesieve-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/usesieve-com/overlays/usesieve-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usesieve-com-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/usesieve-com/llms/usesieve-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usesieve-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usesieve-com/hosts/usesieve-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usesieve-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/usesieve-com/integrations/usesieve-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usesieve-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usesieve-com/vendors/usesieve-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usesieve-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usesieve-com/security/usesieve-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usesieve-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usesieve.com/
- group: docs
  title: ''
  type: Documentation
  url: https://usesieve.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://usesieve.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://usesieve.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://usesieve.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://scrape.usesieve.com/
- group: operate
  title: ''
  type: Support
  url: https://usesieve.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://usesieve.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usesieve.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usesieve.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://usesieve.com/brokers/security
created: '2026-12-24'
description: sieve (Sieve Data Inc., a Delaware corporation backed by Y Combinator) turns websites, PDFs, filings and other unstructured sources into accurate, structured data for investment and data teams, combining AI extraction with expert human validation. Its products include an AI web scraping agent, document processing, change monitoring of web sources and an Excel add-in, with a developer API for starting scrape runs, retrieving results, managing change monitors and receiving webhooks.
image: https://usesieve.com/og-image.png
json_schemas:
- name: PostApiScrapesRequest
  property_count: 4
  slug: usesieve-com-post-api-scrapes-request
- name: PostApiScrapesResponse
  property_count: 3
  slug: usesieve-com-post-api-scrapes-response
jsonld:
- class_count: 2
  name: Usesieve Com Context
  property_count: 7
  slug: usesieve-com-context
layout: provider
modified: '2026-12-24'
name: sieve
nav: Providers
network: true
overview: 'sieve is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Extraction, Web Scraping, Document Processing, and Artificial Intelligence.


  The sieve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  sieve''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, support, and 21 more developer resources.'
plans:
- name: sieve Plans Pricing
  plan_count: 2
  slug: usesieve-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: sieve Rate Limits
  slug: usesieve-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: sieve API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: usesieve-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 9.5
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
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: sieve Authentication
  slug: usesieve-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sieve Domain Security
  slug: usesieve-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: start-scrape-run
  slug: usesieve-com-start-scrape-run
  url: https://artifacts.apis.io/usesieve-com/skills/usesieve-com-start-scrape-run.md
slug: usesieve-com
tags:
- Company
- Data Extraction
- Web Scraping
- Document Processing
- Artificial Intelligence
- Monitoring
- Financial Data
- Y Combinator
website: https://usesieve.com/
---
