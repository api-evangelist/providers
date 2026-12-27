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
    operation_distinctiveness: false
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
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Metaforms API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Metaforms API
  slug: metaforms-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/metaforms/rules/metaforms-rules.yml
  title: ''
  type: Spectral
  url: rules/metaforms-rules.yml
- group: design
  href: https://artifacts.apis.io/metaforms/json-ld/metaforms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/metaforms-context.jsonld
- group: design
  href: https://artifacts.apis.io/metaforms/vocabulary/metaforms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/metaforms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/metaforms/data-model/metaforms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metaforms-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.metaforms.ai/trust
- group: design
  href: https://artifacts.apis.io/metaforms/conformance/metaforms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metaforms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metaforms/llms/metaforms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metaforms-llms.txt
- group: auth
  href: https://artifacts.apis.io/metaforms/well-known/metaforms-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/metaforms-support-security.txt
- group: agent
  href: https://artifacts.apis.io/metaforms/well-known/metaforms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metaforms-well-known.yml
- group: auth
  href: https://artifacts.apis.io/metaforms/security/metaforms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metaforms-trust-center.yml
- group: other
  href: https://artifacts.apis.io/metaforms/hosts/metaforms-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/metaforms-hosts.yml
- group: other
  href: https://artifacts.apis.io/metaforms/vendors/metaforms-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/metaforms-vendors.yml
- group: auth
  href: https://artifacts.apis.io/metaforms/security/metaforms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metaforms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metaforms.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.metaforms.ai/about
- group: docs
  title: ''
  type: Documentation
  url: https://help.metaforms.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://app.metaforms.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.metaforms.ai/professional-services
- group: operate
  title: ''
  type: Support
  url: https://help.metaforms.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.metaforms.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metaforms.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metaforms.ai/privacy-policy
coverage:
  checked: '2026-12-19'
  detail: OpenAPI spec fetched does not belong to Metaforms; no verifiable contract on provider's domain.
  evidence:
  - status: 200
    url: https://api.metaforms.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Metaforms provides AI‑driven agents that assist market research agencies and sample providers in programming surveys, testing logic, validating data, and producing tabulated results. Their platform integrates professional services, agentic‑flow tools, and a marketplace, enabling teams to streamline delivery, improve efficiency, and maintain quality without disrupting existing workflows. Metaforms emphasizes honest, grounded AI infrastructure tailored for research operations, offering a secure environment, comprehensive documentation, and support resources for its users.
image: https://www.metaforms.ai/opengraph-image.png
json_schemas:
- name: GetSurveyProgrammingQualtricsLegacyToUnifiedTransitionQuickR
  property_count: 3
  slug: metaforms-get-survey-programming-qualtrics-legacy-to-unified-transition-quick-r
jsonld:
- class_count: 1
  name: Metaforms Context
  property_count: 3
  slug: metaforms-context
layout: provider
modified: '2026-12-15'
name: Metaforms
nav: Providers
network: true
overview: 'Metaforms is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Market Research, Survey Automation, and Data Validation.


  The Metaforms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Metaforms'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 17 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Metaforms API Rules
  rule_count: 37
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 2
  slug: metaforms-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 31.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.6
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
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
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Metaforms Domain Security
  slug: metaforms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Metaforms Trust Center
  slug: metaforms-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: metaforms
tags:
- Company
- Artificial Intelligence
- Market Research
- Survey Automation
- Data Validation
website: https://metaforms.ai
---
