---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: quarter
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
    pagination_ratio: na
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
  score: 20.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer documentation for Azul products including Core, Prime, Intelligence Cloud, and Payara.
  name: Azul Documentation
  slug: azul-documentation
- baseURL: https://repos.azul.com
  baseurl_source: declared
  description: Azul API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Azul API
  slug: azul-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/azul/plans/azul-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azul-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/azul/rules/azul-rules.yml
  title: ''
  type: Spectral
  url: rules/azul-rules.yml
- group: design
  href: https://artifacts.apis.io/azul/json-ld/azul-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azul-context.jsonld
- group: design
  href: https://artifacts.apis.io/azul/vocabulary/azul-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azul-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azul/data-model/azul-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azul-data-model.yml
- group: build
  href: https://artifacts.apis.io/azul/cli/azul-cli.yml
  title: ''
  type: CLI
  url: cli/azul-cli.yml
- group: auth
  href: https://artifacts.apis.io/azul/authentication/azul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azul-authentication.yml
- group: design
  href: https://artifacts.apis.io/azul/conformance/azul-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azul-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azul/llms/azul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azul-llms.txt
- group: agent
  href: https://artifacts.apis.io/azul/well-known/azul-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azul-well-known.yml
- group: other
  href: https://artifacts.apis.io/azul/hosts/azul-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azul-hosts.yml
- group: other
  href: https://artifacts.apis.io/azul/vendors/azul-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azul-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.azul.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.azul.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azul.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.azul.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.azul.com/products/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.azul.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.azul.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.azul.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: http://docs.azul.com/prime/prime-quick-start-apt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.azul.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.azul.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/azul/security/azul-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/azul-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/azul/security/azul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azul-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://azul.com
coverage:
  checked: '2026-12-10'
  detail: Documentation site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.azul.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Azul provides high‑performance, secure Java runtimes and platforms for modern cloud enterprises. Their offerings include Azul Core, a drop‑in OpenJDK replacement, and Azul Prime, a performance‑optimized Java platform that supports AI workloads while reducing cloud costs. The company emphasizes security with regular patches, extensive support, and a focus on reliability for industries such as finance, retail, gaming, and education. Azul’s solutions help organizations migrate from Oracle Java, improve application response consistency, and leverage technologies like Kafka, Cassandra, and Spark.
image: https://www.azul.com/wp-content/uploads/azul-social-share.png
json_schemas:
- name: GetMetadataV1ZingPackagesResponse
  property_count: 10
  slug: azul-get-metadata-v1-zing-packages-response
- name: GetMetadataV1ZuluPackagesResponse
  property_count: 9
  slug: azul-get-metadata-v1-zulu-packages-response
- name: GetMetadataV1ZuluPackagesResponse2
  property_count: 9
  slug: azul-get-metadata-v1-zulu-packages-response2
jsonld:
- class_count: 3
  name: Azul Context
  property_count: 11
  slug: azul-context
layout: provider
modified: '2026-12-10'
name: Azul
nav: Providers
network: true
overview: 'Azul is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Java, Cloud, Performance, Security, and Enterprise.


  The Azul catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azul''s developer surface includes CLI, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Azul Plans Pricing
  plan_count: 3
  slug: azul-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Azul API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 1
  slug: azul-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 40.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 55.8
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 41.9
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
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Azul Authentication
  slug: azul-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Azul Domain Security
  slug: azul-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Azul Trust Center
  slug: azul-trust-center
  summary_line: trust center published
slug: azul
tags:
- Java
- Cloud
- Performance
- Security
- Enterprise
website: https://azul.com
---
