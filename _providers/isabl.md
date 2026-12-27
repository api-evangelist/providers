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
    auth_clarity: bearer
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Isabl platform providing access to oncology diagnostic data and metadata.
  name: Isabl API
  slug: isabl-api-2
- description: Isabl API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Isabl API
  slug: isabl-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/isabl/rules/isabl-rules.yml
  title: ''
  type: Spectral
  url: rules/isabl-rules.yml
- group: design
  href: https://artifacts.apis.io/isabl/json-ld/isabl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isabl-context.jsonld
- group: design
  href: https://artifacts.apis.io/isabl/vocabulary/isabl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isabl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/isabl/data-model/isabl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isabl-data-model.yml
- group: design
  href: https://artifacts.apis.io/isabl/conformance/isabl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isabl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/isabl/llms/isabl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isabl-llms.txt
- group: agent
  href: https://artifacts.apis.io/isabl/well-known/isabl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isabl-well-known.yml
- group: other
  href: https://artifacts.apis.io/isabl/hosts/isabl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isabl-hosts.yml
- group: other
  href: https://artifacts.apis.io/isabl/vendors/isabl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isabl-vendors.yml
- group: build
  href: https://artifacts.apis.io/isabl/packages/isabl-packages.yml
  title: ''
  type: SDKs
  url: packages/isabl-packages.yml
- group: build
  href: https://artifacts.apis.io/isabl/packages/isabl-packages.yml
  title: ''
  type: Packages
  url: packages/isabl-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.isabl.io/tos-policy
- group: auth
  title: ''
  type: Security
  url: https://www.isabl.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.isabl.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asd1289
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.isabl.io/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.isabl.io/
- group: auth
  href: https://artifacts.apis.io/isabl/security/isabl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isabl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isabl/security/isabl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isabl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://isabl.io
created: '2026-12-17'
description: Isabl is a healthcare technology company focused on oncology diagnostics, offering a comprehensive molecular testing platform that empowers clinicians with detailed genomic insights to guide personalized cancer treatment decisions. The service integrates advanced sequencing, data analysis, and reporting tools to streamline the diagnostic workflow for patients and providers.
image: https://isabl.io/cover.jpg
json_schemas:
- name: GetIndexMdResponse
  property_count: 3
  slug: isabl-get-index-md-response
- name: PostApiV1IndividualsRequest
  property_count: 6
  slug: isabl-post-api-v1-individuals-request
- name: PostApiV1RestAuthLoginRequest
  property_count: 2
  slug: isabl-post-api-v1-rest-auth-login-request
- name: PostRequest
  property_count: 4
  slug: isabl-post-request
jsonld:
- class_count: 4
  name: Isabl Context
  property_count: 11
  slug: isabl-context
layout: provider
modified: '2026-12-17'
name: Isabl
nav: Providers
network: true
overview: 'Isabl is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oncology, Diagnostics, Genomics, and Healthcare.


  The Isabl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Isabl''s developer surface includes getting-started guide, documentation, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Isabl API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: isabl-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 12.1
      score: 22.0
      weight: 0.15
    base: 26.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 27.5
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Isabl Domain Security
  slug: isabl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Isabl Vulnerability Disclosure
  slug: isabl-vulnerability-disclosure
  summary_line: no policy recorded
slug: isabl
tags:
- Company
- Oncology
- Diagnostics
- Genomics
- Healthcare
website: http://isabl.io
---
