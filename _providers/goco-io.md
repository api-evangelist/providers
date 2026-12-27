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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://assets.goco.io
  baseurl_source: declared
  description: GoCo.io API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GoCo.io API
  slug: goco-io-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/goco-io/capabilities/goco-io-capability-edges.yml
  title: GoCo.io Business Capability Map
  type: CapabilityMap
  url: capabilities/goco-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/goco-io/rules/goco-io-rules.yml
  title: ''
  type: Spectral
  url: rules/goco-io-rules.yml
- group: design
  href: https://artifacts.apis.io/goco-io/json-ld/goco-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goco-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/goco-io/vocabulary/goco-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goco-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/goco-io/data-model/goco-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goco-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/goco-io/conformance/goco-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goco-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/goco-io/hosts/goco-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goco-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/goco-io/vendors/goco-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goco-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.goco.io/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goco.io/
- group: auth
  title: ''
  type: Security
  url: https://www.goco.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goco.io/legal-stuff/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.goco.io/about/press
- group: company
  title: ''
  type: Blog
  url: https://www.goco.io/blog/ebooks
- group: start
  title: ''
  type: GettingStarted
  url: https://help.goco.io/en/can-i-remind-my-new-hires-to-finish-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://developers.goco.io/
- group: auth
  href: https://artifacts.apis.io/goco-io/security/goco-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/goco-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/goco-io/security/goco-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goco-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goco.io/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the documented developer portal.
  evidence:
  - status: 200
    url: https://developers.goco.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GoCo.io provides an all‑in‑one HR platform offering payroll, benefits, compliance, and workforce management tools. The company, now part of Intuit following an acquisition, serves businesses of all sizes with cloud‑based HR solutions. Its website details product features, legal information, and integration options, and includes links to press releases, security, and privacy policies.
image: https://www.goco.io/img/containers/assets/goco/content/pages/featured_pages/simplify-your-hr-&-prioritize-your-people---goco-ft-image.png/13284baac9332fd1a7ec030b3cc3e1b5/simplify-your-hr-&-prioritize-your-people---goco-ft-image.png
json_schemas:
- name: GetEmployeeDocuments2537AedaB7724Db3B18C08274Dcf471CAgxlkkkp
  property_count: 1
  slug: goco-io-get-employee-documents2537-aeda-b7724-db3-b18-c08274-dcf471-cagxlkkkp
jsonld:
- class_count: 1
  name: Goco Io Context
  property_count: 1
  slug: goco-io-context
layout: provider
modified: '2026-12-02'
name: GoCo.io
nav: Providers
network: true
overview: 'GoCo.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Payroll, Benefits, Workforce Management, and Intuit.


  The GoCo.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoCo.io''s developer surface includes support, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: GoCo.io API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: goco-io-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 18.8
      score: 20.7
      weight: 0.15
    base: 26.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 26.3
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
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goco-io/goco-io-2026-12-08T212644.png
security:
- kind: domain-security
  name: GoCo.io Domain Security
  slug: goco-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GoCo.io Trust Center
  slug: goco-io-trust-center
  summary_line: trust center published
slug: goco-io
tags:
- Human Resources
- Payroll
- Benefits
- Workforce Management
- Intuit
website: https://www.goco.io/
---
