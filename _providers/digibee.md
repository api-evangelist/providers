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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Digibee Integration Platform triggers.
  name: Digibee API
  slug: digibee-api-2
- description: Digibee API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Digibee API
  slug: digibee-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/digibee/rules/digibee-rules.yml
  title: ''
  type: Spectral
  url: rules/digibee-rules.yml
- group: design
  href: https://artifacts.apis.io/digibee/json-ld/digibee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digibee-context.jsonld
- group: design
  href: https://artifacts.apis.io/digibee/vocabulary/digibee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digibee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/digibee/data-model/digibee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digibee-data-model.yml
- group: design
  href: https://artifacts.apis.io/digibee/conventions/digibee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digibee-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.digibee.com/
- group: design
  href: https://artifacts.apis.io/digibee/conformance/digibee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digibee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/digibee/llms/digibee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digibee-llms.txt
- group: agent
  href: https://artifacts.apis.io/digibee/well-known/digibee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digibee-well-known.yml
- group: other
  href: https://artifacts.apis.io/digibee/hosts/digibee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digibee-hosts.yml
- group: other
  href: https://artifacts.apis.io/digibee/vendors/digibee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digibee-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.digibee.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digibee.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.digibee.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.digibee.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.digibee.com/documentation/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.digibee.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.digibee.com/documentation/platform-administration/administration/digibeectl/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.digibee.com/
- group: auth
  href: https://artifacts.apis.io/digibee/security/digibee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/digibee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/digibee/security/digibee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digibee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digibee.com
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://docs.digibee.com/documentation/connectors-and-triggers/triggers/web-protocols/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Digibee provides an AI‑native integration platform that enables enterprises to design, automate, and govern complex workflows across cloud services, SaaS applications, and on‑premise systems. Leveraging a visual builder, pre‑built connectors, and an enterprise‑grade MCP, Digibee helps organizations accelerate digital transformation, ensure data security, and achieve operational efficiency across finance, HR, IT, and more.
image: https://cdn.prod.website-files.com/6a5e3bacf0ad99d84aec8167/6a5e3bacf0ad99d84aec817d_ogImage.png
json_schemas:
- name: GetProductsResponse
  property_count: 4
  slug: digibee-get-products-response
jsonld:
- class_count: 1
  name: Digibee Context
  property_count: 4
  slug: digibee-context
layout: provider
modified: '2026-11-30'
name: Digibee
nav: Providers
network: true
overview: 'Digibee is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Artificial Intelligence, Automation, Enterprise, and Platform.


  The Digibee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Digibee''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Digibee API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: digibee-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 17.7
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Digibee Domain Security
  slug: digibee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Digibee Trust Center
  slug: digibee-trust-center
  summary_line: SOC 2, PCI DSS
slug: digibee
tags:
- Integration
- Artificial Intelligence
- Automation
- Enterprise
- Platform
website: https://www.digibee.com
---
