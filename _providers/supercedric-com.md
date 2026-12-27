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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Cedric live AI onboarding agent
  name: Cedric API
  slug: cedric-api
- baseURL: https://supercedric.com
  baseurl_source: declared
  description: Supercedric API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Supercedric API
  slug: supercedric-com-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/supercedric-com/rules/supercedric-com-rules.yml
  title: ''
  type: Spectral
  url: rules/supercedric-com-rules.yml
- group: design
  href: https://artifacts.apis.io/supercedric-com/json-ld/supercedric-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supercedric-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/supercedric-com/vocabulary/supercedric-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supercedric-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/supercedric-com/data-model/supercedric-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supercedric-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/supercedric-com/conformance/supercedric-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supercedric-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supercedric-com/llms/supercedric-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supercedric-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/supercedric-com/well-known/supercedric-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supercedric-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/supercedric-com/hosts/supercedric-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supercedric-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/supercedric-com/vendors/supercedric-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supercedric-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supercedric.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://supercedric.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://supercedric.com/solutions/customer-success
- group: auth
  href: https://artifacts.apis.io/supercedric-com/security/supercedric-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supercedric-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supercedric.com
- group: docs
  title: ''
  type: Documentation
  url: https://supercedric.com/docs/api
coverage:
  checked: '2026-12-13'
  detail: Documentation is a client‑side SPA without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://supercedric.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Supercedric provides Cedric, a live AI agent that helps users adopt software by guiding them through workflows in real time via voice and screen sharing. The platform integrates with tools like Notion, Confluence, Zendesk, GitHub, and video conferencing services, offering pre‑sales demos, post‑sales onboarding, and ongoing support. It targets learning & development, sales enablement, customer success, and product adoption across industries such as marketplaces, vertical SaaS, e‑commerce, hospitality, proptech, logistics, accounting, HR, fintech, and cloud IT. The service offers a free 1,000‑minute trial and aims to accelerate software adoption for teams and customers.
image: https://supercedric.com/assets/cedric-logo.png
json_schemas:
- name: PatchApiV1FindingsFindingRequest
  property_count: 2
  slug: supercedric-com-patch-api-v1-findings-finding-request
- name: PostApiV1DemosRequest
  property_count: 22
  slug: supercedric-com-post-api-v1-demos-request
- name: PostApiV1ImagesRequest
  property_count: 1
  slug: supercedric-com-post-api-v1-images-request
- name: PostApiV1ImagesResponse
  property_count: 1
  slug: supercedric-com-post-api-v1-images-response
jsonld:
- class_count: 4
  name: Supercedric Com Context
  property_count: 26
  slug: supercedric-com-context
layout: provider
modified: '2026-12-13'
name: Supercedric
nav: Providers
network: true
overview: 'Supercedric is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Onboarding, Live-Agent, Software Adoption, and Enterprise.


  The Supercedric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Supercedric''s developer surface includes engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Supercedric API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: supercedric-com-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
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
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supercedric Domain Security
  slug: supercedric-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: supercedric-com
tags:
- Artificial Intelligence
- Onboarding
- Live-Agent
- Software Adoption
- Enterprise
website: https://supercedric.com
---
