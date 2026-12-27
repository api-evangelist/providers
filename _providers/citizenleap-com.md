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
  score: 15.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CitizenLeap provides a study aid platform for citizenship test preparation across multiple countries, offering free lessons, quizzes, and a premium tier with timed mock exams and AI tutoring.
  name: CitizenLeap API
  slug: citizenleap-api
- baseURL: https://api.citizenleap.com
  baseurl_source: declared
  description: 'Civica API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Civica API
  slug: citizenleap-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/citizenleap-com/capabilities/citizenleap-com-capability-edges.yml
  title: Civica Business Capability Map
  type: CapabilityMap
  url: capabilities/citizenleap-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/citizenleap-com/rules/citizenleap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/citizenleap-com-rules.yml
- group: design
  href: https://artifacts.apis.io/citizenleap-com/json-ld/citizenleap-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citizenleap-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/citizenleap-com/vocabulary/citizenleap-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citizenleap-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/citizenleap-com/data-model/citizenleap-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citizenleap-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/citizenleap-com/errors/citizenleap-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citizenleap-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/citizenleap-com/conformance/citizenleap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citizenleap-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citizenleap-com/llms/citizenleap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citizenleap-com-llms.txt
- group: other
  href: https://artifacts.apis.io/citizenleap-com/hosts/citizenleap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citizenleap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/citizenleap-com/vendors/citizenleap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citizenleap-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citizenleap.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citizenleap.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.citizenleap.com/
- group: auth
  href: https://artifacts.apis.io/citizenleap-com/security/citizenleap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citizenleap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citizenleap.com/
- group: commercial
  href: https://artifacts.apis.io/citizenleap-com/terms/citizenleap-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citizenleap-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citizenleap-com/privacy/citizenleap-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citizenleap-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citizenleap-com/eligibility/citizenleap-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citizenleap-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citizenleap-com/ai-preferences/citizenleap-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citizenleap-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citizenleap-com/data-license/citizenleap-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citizenleap-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: Developer portal pages are rendered with JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://dev.citizenleap.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: Civica provides an independent study aid for citizenship and naturalisation test preparation across eight countries, offering free lessons, level‑based quizzes, and practice questions. It also offers a premium tier with timed mock exams, audio, and AI tutoring. Owned by Saaram Labs, Civica emphasizes that it is not affiliated with any government or official test provider.
image: https://citizenleap.com/og-image.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: citizenleap-com-post-mcp-request
jsonld:
- class_count: 2
  name: Citizenleap Com Context
  property_count: 5
  slug: citizenleap-com-context
layout: provider
modified: '2026-11-03'
name: Civica
nav: Providers
network: true
overview: 'Civica is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Citizenship, Test Prep, Software-as-a-Service, and Civica.


  The Civica catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Civica''s developer surface includes documentation and 19 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Civica API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: citizenleap-com-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 22.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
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
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Civica Domain Security
  slug: citizenleap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citizenleap-com
tags:
- Education
- Citizenship
- Test Prep
- Software-as-a-Service
- Civica
website: https://citizenleap.com/
---
