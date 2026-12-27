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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for BytePlus services as listed in the documentation.
  name: BytePlus API
  slug: byteplus-api-2
- baseURL: https://ecs.cn-beijing.byteplusapi.com.cn
  baseurl_source: declared
  description: The BytePlus API API from BytePlus — 1 operation(s) for byteplus api.
  name: BytePlus BytePlus API
  slug: byteplus-byteplus-api-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/byteplus/rules/byteplus-rules.yml
  title: ''
  type: Spectral
  url: rules/byteplus-rules.yml
- group: design
  href: https://artifacts.apis.io/byteplus/json-ld/byteplus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/byteplus-context.jsonld
- group: design
  href: https://artifacts.apis.io/byteplus/vocabulary/byteplus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/byteplus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/byteplus/data-model/byteplus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/byteplus-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.byteplus.com/en/trust
- group: auth
  href: https://artifacts.apis.io/byteplus/security/byteplus-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/byteplus-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/byteplus/conformance/byteplus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/byteplus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/byteplus/llms/byteplus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/byteplus-llms.txt
- group: agent
  href: https://artifacts.apis.io/byteplus/well-known/byteplus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/byteplus-well-known.yml
- group: other
  href: https://artifacts.apis.io/byteplus/hosts/byteplus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/byteplus-hosts.yml
- group: other
  href: https://artifacts.apis.io/byteplus/vendors/byteplus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/byteplus-vendors.yml
- group: build
  href: https://artifacts.apis.io/byteplus/packages/byteplus-packages.yml
  title: ''
  type: SDKs
  url: packages/byteplus-packages.yml
- group: build
  href: https://artifacts.apis.io/byteplus/packages/byteplus-packages.yml
  title: ''
  type: Packages
  url: packages/byteplus-packages.yml
- group: auth
  href: https://artifacts.apis.io/byteplus/security/byteplus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/byteplus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/byteplus/security/byteplus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/byteplus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/byteplus/security/byteplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byteplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.byteplus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.byteplus.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.byteplus.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.byteplus.com/api-explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://www.byteplus.com/en/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.byteplus.com/en/support-hub
- group: company
  title: ''
  type: Blog
  url: https://www.byteplus.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.byteplus.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.byteplus.com/en/legal/docs/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.byteplus.com/en/legal/docs/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/byteplus/terms/byteplus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/byteplus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/byteplus/eligibility/byteplus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/byteplus-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://byteplus.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.byteplus.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-03'
  detail: API explorer pages render via JavaScript and return HTML shells, no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://api.byteplus.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: BytePlus provides AI-native cloud services enabling enterprises to integrate advanced machine learning models for vision, speech, and recommendation into their applications. The platform offers a suite of products such as ModelArk, BytePlus Voice, and Kickart, delivering scalable inference, data analytics, and media processing capabilities. Founded as a technology arm of ByteDance, BytePlus serves global customers across industries, emphasizing performance, security, and ease of integration through robust APIs and developer tools.
json_schemas:
- name: GetResponse
  property_count: 2
  slug: byteplus-get-response
jsonld:
- class_count: 1
  name: Byteplus Context
  property_count: 2
  slug: byteplus-context
layout: provider
modified: '2026-10-03'
name: BytePlus
nav: Providers
network: true
overview: 'BytePlus is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including BytePlus API, and 1 more. Tagged areas include Artificial Intelligence, Cloud, Enterprise, Machine Learning, and Platform.


  The BytePlus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BytePlus'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 24 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: BytePlus API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: byteplus-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 25.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 22.6
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 27.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/byteplus/byteplus-2026-10-11T102640.png
security:
- kind: domain-security
  name: BytePlus Domain Security
  slug: byteplus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BytePlus Vulnerability Disclosure
  slug: byteplus-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BytePlus Trust Center
  slug: byteplus-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, PCI DSS, CSA STAR
slug: byteplus
tags:
- Artificial Intelligence
- Cloud
- Enterprise
- Machine Learning
- Platform
website: https://www.byteplus.com
---
