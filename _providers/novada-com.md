---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Novada provides web scraping and proxy APIs documented at the developer portal.
  name: Novada API
  slug: novada-api
- baseURL: https://scraperapi.novada.com
  baseurl_source: declared
  description: 'Novada Labs GmbH API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Novada Labs GmbH API
  slug: novada-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/novada-com/capabilities/novada-com-capability-edges.yml
  title: Novada Labs GmbH Business Capability Map
  type: CapabilityMap
  url: capabilities/novada-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/novada-com/plans/novada-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novada-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/novada-com/rules/novada-com-rules.yml
  title: ''
  type: Spectral
  url: rules/novada-com-rules.yml
- group: design
  href: https://artifacts.apis.io/novada-com/json-ld/novada-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/novada-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/novada-com/vocabulary/novada-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novada-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/novada-com/data-model/novada-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novada-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/novada-com/conformance/novada-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novada-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novada-com/llms/novada-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novada-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/novada-com/well-known/novada-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novada-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/novada-com/hosts/novada-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novada-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/novada-com/vendors/novada-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novada-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.novada.com/sign-up/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.novada.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.novada.com/novada
- group: company
  title: ''
  type: Blog
  url: https://www.novada.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.novada.com/novada/proxies/rotating-residential-proxy/getting-started
- group: auth
  href: https://artifacts.apis.io/novada-com/security/novada-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novada-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novada.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.novada.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novada.com/legal/imprint/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novada.com/legal/imprint/
coverage:
  checked: '2026-11-19'
  detail: Developer portal provides markdown docs but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://developer.novada.com/novada/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Novada Labs GmbH provides web scraping solutions and a proxy network for businesses, offering APIs for structured data collection from search engines, e‑commerce sites, social media, and video platforms. Their services include Scraper API, SERP API, Browser API, Video Data API, and a range of residential and datacenter proxy products, with customizable datasets and enterprise‑grade support.
image: https://www.novada.com/images/share_img_2026.png
json_schemas:
- name: GetSearchResponse
  property_count: 31
  slug: novada-com-get-search-response
jsonld:
- class_count: 1
  name: Novada Com Context
  property_count: 31
  slug: novada-com-context
layout: provider
modified: '2026-11-19'
name: Novada Labs GmbH
nav: Providers
network: true
overview: 'Novada Labs GmbH is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Web Scraping, Proxy Network, Data API, Enterprise Services, and Novada.


  The Novada Labs GmbH catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Novada Labs GmbH''s developer surface includes signup flow, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Novada Labs GmbH Plans Pricing
  plan_count: 12
  slug: novada-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Novada Labs GmbH API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: novada-com-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 33.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.1
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novada Labs GmbH Domain Security
  slug: novada-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novada-com
tags:
- Web Scraping
- Proxy Network
- Data API
- Enterprise Services
- Novada
website: https://novada.com/
---
