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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Lara is an adaptive translation AI platform offering translation, audio, document, and language detection APIs.
  name: Lara
  slug: lara
- description: 'ModernMT API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-10-27); not the provider''s own document.'
  name: ModernMT API
  slug: modernmt-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/modernmt/capabilities/modernmt-capability-edges.yml
  title: ModernMT Business Capability Map
  type: CapabilityMap
  url: capabilities/modernmt-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/modernmt/rules/modernmt-rules.yml
  title: ''
  type: Spectral
  url: rules/modernmt-rules.yml
- group: design
  href: https://artifacts.apis.io/modernmt/json-ld/modernmt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modernmt-context.jsonld
- group: design
  href: https://artifacts.apis.io/modernmt/vocabulary/modernmt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modernmt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/modernmt/data-model/modernmt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modernmt-data-model.yml
- group: build
  href: https://artifacts.apis.io/modernmt/cli/modernmt-cli.yml
  title: ''
  type: CLI
  url: cli/modernmt-cli.yml
- group: design
  href: https://artifacts.apis.io/modernmt/conformance/modernmt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modernmt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modernmt/mcp/modernmt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modernmt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modernmt/well-known/modernmt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modernmt-well-known.yml
- group: other
  href: https://artifacts.apis.io/modernmt/hosts/modernmt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modernmt-hosts.yml
- group: other
  href: https://artifacts.apis.io/modernmt/vendors/modernmt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modernmt-vendors.yml
- group: build
  href: https://artifacts.apis.io/modernmt/packages/modernmt-packages.yml
  title: ''
  type: SDKs
  url: packages/modernmt-packages.yml
- group: build
  href: https://artifacts.apis.io/modernmt/packages/modernmt-packages.yml
  title: ''
  type: Packages
  url: packages/modernmt-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.modernmt.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.modernmt.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.laratranslate.com/docs/switch-from-modernmt
- group: auth
  href: https://artifacts.apis.io/modernmt/security/modernmt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modernmt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.modernmt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.laratranslate.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.laratranslate.com/docs/translation-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.laratranslate.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://laratranslate.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modernmt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modernmt.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.laratranslate.com
- group: commercial
  href: https://artifacts.apis.io/modernmt/terms/modernmt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modernmt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modernmt/privacy/modernmt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modernmt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modernmt/eligibility/modernmt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modernmt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modernmt/ai-preferences/modernmt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modernmt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/modernmt/data-license/modernmt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modernmt-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Developer docs are served as HTML shells requiring JavaScript; no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developers.laratranslate.com/docs/translation-api.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: ModernMT provides AI-powered translation services and is transitioning to Lara, a next‑generation translation platform. The company offers API access for text, document, image, and audio translation, supporting over 200 languages and various file formats. Existing ModernMT API keys remain valid until the end of 2026, after which users are encouraged to migrate to Lara for enhanced quality and new features.
image: https://www.modernmt.com/assets/images/cover/MMT-og-1-min.png
json_schemas:
- name: GetContextVectorResponse
  property_count: 2
  slug: modernmt-get-context-vector-response
- name: GetTranslateBatchResponse
  property_count: 2
  slug: modernmt-get-translate-batch-response
- name: GetTranslateDetectResponse
  property_count: 2
  slug: modernmt-get-translate-detect-response
- name: GetTranslateLanguagesResponse
  property_count: 2
  slug: modernmt-get-translate-languages-response
- name: GetTranslateResponse
  property_count: 2
  slug: modernmt-get-translate-response
- name: PostRequest
  property_count: 5
  slug: modernmt-post-request
- name: PostResponse
  property_count: 2
  slug: modernmt-post-response
jsonld:
- class_count: 19
  name: Modernmt Context
  property_count: 12
  slug: modernmt-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.laratranslate.com.
  name: ModernMT MCP Server
  slug: modernmt-mcp-yml
modified: '2026-10-27'
name: ModernMT
nav: Providers
network: true
overview: 'ModernMT is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Translation, and Multilingual.


  The ModernMT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ModernMT''s developer surface includes CLI, engineering blog, documentation, API reference, getting-started guide, pricing, support, and 23 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ModernMT API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: modernmt-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 34.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 41.9
    discoverability: 61.7
    operational_transparency: 0.0
  previous_composite: 34.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modernmt/modernmt-2026-11-03T135747.png
security:
- kind: authentication
  name: ModernMT Authentication
  slug: modernmt-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ModernMT Domain Security
  slug: modernmt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: get-modernmt
  slug: modernmt-get-modernmt-skill
  url: https://artifacts.apis.io/modernmt/skills/modernmt-get-modernmt-skill.md
- name: translate-batch
  slug: modernmt-post-skill
  url: https://artifacts.apis.io/modernmt/skills/modernmt-post-skill.md
slug: modernmt
tags:
- Company
- Artificial Intelligence
- Translation
- Multilingual
website: https://www.modernmt.com/
---
