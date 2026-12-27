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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent / MCP / CLI API for Harukibox platform
  name: Harukibox Agent API
  slug: harukibox-agent-api
- baseURL: https://harukibox.com/api/agent
  baseurl_source: declared
  description: Agent / MCP / CLI 用的 harukibox API。所有端點以 Bearer token 認證，token 透過 @harukibox/cli 跑 `harukibox login`（OAuth PKCE 或 device flow）取得。每個 token 屬於某個 user 並繼承其 organization 權限；token 只能存取 token 擁有者的 organizat
  name: harukibox Agent API API
  slug: harukibox-agent-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/harukibox-com/rules/harukibox-com-rules.yml
  title: ''
  type: Spectral
  url: rules/harukibox-com-rules.yml
- group: design
  href: https://artifacts.apis.io/harukibox-com/json-ld/harukibox-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harukibox-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/harukibox-com/vocabulary/harukibox-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harukibox-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/harukibox-com/conformance/harukibox-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harukibox-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/harukibox-com/data-model/harukibox-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harukibox-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/harukibox-com/errors/harukibox-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harukibox-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/harukibox-com/llms/harukibox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harukibox-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/harukibox-com/well-known/harukibox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harukibox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/harukibox-com/hosts/harukibox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harukibox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/harukibox-com/vendors/harukibox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harukibox-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harukibox.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://harukibox.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harukibox.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://harukibox.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://harukibox.com/docs
- group: auth
  href: https://artifacts.apis.io/harukibox-com/security/harukibox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harukibox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harukibox.com/
created: '2026-11-10'
description: Harukibox provides a SaaS management backend tailored for Japanese purchasing agents, offering features such as order tracking, inventory control, automated shipping cost allocation, buyer self‑service portals, and free perpetual tier. The platform replaces Excel and LINE workflows, supports iOS apps, and emphasizes security with HTTPS and optional two‑factor authentication. It targets sellers handling cross‑border purchases, streamlining operations and enhancing customer experience.
image: https://harukibox.com/img/og-default.png
json_schemas:
- name: BuyersList
  property_count: 3
  slug: harukibox-com-buyers-list
- name: Me
  property_count: 2
  slug: harukibox-com-me
- name: Product
  property_count: 15
  slug: harukibox-com-product
- name: ProductsList
  property_count: 3
  slug: harukibox-com-products-list
- name: RegistrationCreate
  property_count: 8
  slug: harukibox-com-registration-create
- name: RegistrationsList
  property_count: 3
  slug: harukibox-com-registrations-list
jsonld:
- class_count: 11
  name: Harukibox Com Context
  property_count: 32
  slug: harukibox-com-context
layout: provider
modified: '2026-11-10'
name: Harukibox
nav: Providers
network: true
overview: 'Harukibox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent API API, and 1 more. Tagged areas include Software-as-a-Service, Japanese, E-Commerce, Inventory, and Shipping.


  The Harukibox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Harukibox''s developer surface includes support, API reference, and 15 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Harukibox API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: harukibox-com-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/harukibox-com/harukibox-com-2026-12-08T213939.png
security:
- kind: domain-security
  name: Harukibox Domain Security
  slug: harukibox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harukibox-com
tags:
- Software-as-a-Service
- Japanese
- E-Commerce
- Inventory
- Shipping
website: https://harukibox.com/
---
