---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: PaketSoft Agentic Access
  operation_count: 20
  slug: paketsoft-com-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL_template: https://{magaza}/api/v1
  baseurl_source: spec_template
  description: The Katalog API from PaketSoft — 2 operation(s) for katalog.
  name: PaketSoft Katalog API
  slug: paketsoft-com-katalog-api
- baseURL_template: https://{magaza}/api/v1
  baseurl_source: spec_template
  description: The Kuponlar API from PaketSoft — 1 operation(s) for kuponlar.
  name: PaketSoft Kuponlar API
  slug: paketsoft-com-kuponlar-api
- baseURL_template: https://{magaza}/api/v1
  baseurl_source: spec_template
  description: The Müşteriler API from PaketSoft — 2 operation(s) for müşteriler.
  name: PaketSoft Müşteriler API
  slug: paketsoft-com-m-teriler-api
- baseURL_template: https://{magaza}/api/v1
  baseurl_source: spec_template
  description: The Ürünler API from PaketSoft — 4 operation(s) for ürünler.
  name: PaketSoft Ürünler API
  slug: paketsoft-com-r-nler-api
- baseURL_template: https://{magaza}/api/v1
  baseurl_source: spec_template
  description: The Rapor API from PaketSoft — 1 operation(s) for rapor.
  name: PaketSoft Rapor API
  slug: paketsoft-com-rapor-api
- baseURL_template: https://{magaza}/api/v1
  baseurl_source: spec_template
  description: The Siparişler API from PaketSoft — 3 operation(s) for siparişler.
  name: PaketSoft Siparişler API
  slug: paketsoft-com-sipari-ler-api
- baseURL_template: https://{magaza}/api/v1
  baseurl_source: spec_template
  description: The Webhooklar API from PaketSoft — 1 operation(s) for webhooklar.
  name: PaketSoft Webhooklar API
  slug: paketsoft-com-webhooklar-api
artifact_total: 16
common:
- group: start
  title: ''
  type: Signup
  url: https://paketsoft.com/kayit
- group: commercial
  title: ''
  type: Pricing
  url: https://paketsoft.com/fiyatlar
- group: agent
  href: https://artifacts.apis.io/paketsoft-com/agentic-access/paketsoft-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paketsoft-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/rules/paketsoft-com-rules.yml
  title: ''
  type: Spectral
  url: rules/paketsoft-com-rules.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/json-ld/paketsoft-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paketsoft-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/paketsoft-com/vocabulary/paketsoft-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paketsoft-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paketsoft-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/data-model/paketsoft-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paketsoft-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/errors/paketsoft-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paketsoft-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/conformance/paketsoft-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paketsoft-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paketsoft-com/llms/paketsoft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paketsoft-com-llms.txt
- group: other
  href: https://artifacts.apis.io/paketsoft-com/hosts/paketsoft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paketsoft-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/paketsoft-com/authentication/paketsoft-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paketsoft-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paketsoft-com/security/paketsoft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paketsoft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paketsoft.com
- group: docs
  title: ''
  type: Documentation
  url: https://paketsoft.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://paketsoft.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://paketsoft.com/fiyatlar
created: '2026-11-16'
description: PaketSoft is a Turkish e‑commerce platform that provides a full‑featured store API for managing products, stock, orders, and webhooks. The service enables online retailers to integrate catalog data, inventory updates, order processing, and real‑time notifications into their own applications, offering a seamless e‑commerce solution with customizable storefronts and extensive integration options for payments, shipping, marketplaces, and accounting systems.
image: http://localhost:3120/opengraph-image
json_schemas:
- name: Liste
  property_count: 2
  slug: paketsoft-com-liste
jsonld:
- class_count: 2
  name: Paketsoft Com Context
  property_count: 3
  slug: paketsoft-com-context
layout: provider
modified: '2026-11-16'
name: PaketSoft
nav: Providers
network: true
overview: 'PaketSoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Katalog API, Kuponlar API, Müşteriler API, and 4 more. Tagged areas include E-Commerce, Turkish, Store, and Webhook.


  The PaketSoft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PaketSoft''s developer surface includes signup flow, pricing, authentication, documentation, and 14 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: PaketSoft API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: paketsoft-com-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.2
    catalog_earned_first_party: 0.0
    catalog_gap: 71.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 54.1
    developer_ergonomics: 32.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PaketSoft Authentication
  slug: paketsoft-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: PaketSoft Domain Security
  slug: paketsoft-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: paketsoft-com-add-and-retrieve-product
  slug: paketsoft-com-add-and-retrieve-product
- name: paketsoft-com-kuponlar-create
  slug: paketsoft-com-kuponlar-create
- name: paketsoft-com-webhook-management
  slug: paketsoft-com-webhook-management
slug: paketsoft-com
tags:
- E-Commerce
- Turkish
- Store
- Webhook
website: https://paketsoft.com
---
