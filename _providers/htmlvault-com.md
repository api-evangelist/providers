---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 37.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at https://htmlvault.com/docs, providing endpoints for publishing AI‑generated content, managing links, and webhooks.
  name: HTMLvault API
  slug: htmlvault-api
- description: 'HTMLvault API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HTMLvault API
  slug: htmlvault-com-api
artifact_total: 11
asyncapis:
- description: ''
  name: Htmlvault Com Webhooks
  slug: htmlvault-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/htmlvault-com/plans/htmlvault-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/htmlvault-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/htmlvault-com/rules/htmlvault-com-rules.yml
  title: ''
  type: Spectral
  url: rules/htmlvault-com-rules.yml
- group: design
  href: https://artifacts.apis.io/htmlvault-com/json-ld/htmlvault-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/htmlvault-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/htmlvault-com/vocabulary/htmlvault-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/htmlvault-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/htmlvault-com/asyncapi/htmlvault-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/htmlvault-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/htmlvault-com/data-model/htmlvault-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/htmlvault-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/htmlvault-com/conformance/htmlvault-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/htmlvault-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/htmlvault-com/llms/htmlvault-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/htmlvault-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/htmlvault-com/well-known/htmlvault-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/htmlvault-com-security.txt
- group: agent
  href: https://artifacts.apis.io/htmlvault-com/well-known/htmlvault-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/htmlvault-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/htmlvault-com/hosts/htmlvault-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/htmlvault-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/htmlvault-com/vendors/htmlvault-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/htmlvault-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://htmlvault.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://htmlvault.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://htmlvault.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://htmlvault.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://htmlvault.com/docs
- group: company
  title: ''
  type: Blog
  url: https://htmlvault.com/blog
- group: auth
  href: https://artifacts.apis.io/htmlvault-com/security/htmlvault-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/htmlvault-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/htmlvault-com/security/htmlvault-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htmlvault-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://htmlvault.com/
coverage:
  checked: '2026-11-11'
  detail: Provider docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://htmlvault.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HTMLvault provides a platform for publishing AI‑generated content such as proposals, dashboards, and reports via private shareable links. Users can connect AI assistants like Claude, ChatGPT, or Anthropic to create, update, and track links, with analytics on views and interactions. The service supports multiple plans, including a free tier, and offers webhook integrations for event notifications. It targets sales, marketing, rev‑ops, customer success, and IT teams seeking to streamline AI‑driven content distribution.
image: https://htmlvault.com/opengraph-image
json_schemas:
- name: PostApiV1AssetsRequest
  property_count: 2
  slug: htmlvault-com-post-api-v1-assets-request
- name: PostApiV1Assets4Fqk2Zpx9Lma7Brt1Vcw8ECompleteResponse
  property_count: 1
  slug: htmlvault-com-post-api-v1-assets4-fqk2-zpx9-lma7-brt1-vcw8-ecomplete-response
- name: PostApiV1LinksDocumentRequest
  property_count: 4
  slug: htmlvault-com-post-api-v1-links-document-request
jsonld:
- class_count: 3
  name: Htmlvault Com Context
  property_count: 7
  slug: htmlvault-com-context
layout: provider
modified: '2026-11-11'
name: HTMLvault
nav: Providers
network: true
overview: 'HTMLvault is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Publishing, Links, Software-as-a-Service, and Automation.


  The HTMLvault catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HTMLvault''s developer surface includes pricing, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: HTMLvault Plans Pricing
  plan_count: 4
  slug: htmlvault-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: HTMLvault API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: htmlvault-com-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.16
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 34.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/htmlvault-com/htmlvault-com-2026-12-08T215255.png
security:
- kind: domain-security
  name: HTMLvault Domain Security
  slug: htmlvault-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HTMLvault Vulnerability Disclosure
  slug: htmlvault-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: htmlvault-com
tags:
- Artificial Intelligence
- Publishing
- Links
- Software-as-a-Service
- Automation
website: https://htmlvault.com/
---
