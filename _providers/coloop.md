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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CoLoop provides an AI‑powered qualitative research platform with endpoints documented in their developer docs.
  name: CoLoop API
  slug: coloop-api-2
- baseURL: https://clerk.coloop.ai
  baseurl_source: declared
  description: CoLoop API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: CoLoop API
  slug: coloop-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/coloop/rules/coloop-rules.yml
  title: ''
  type: Spectral
  url: rules/coloop-rules.yml
- group: design
  href: https://artifacts.apis.io/coloop/json-ld/coloop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coloop-context.jsonld
- group: design
  href: https://artifacts.apis.io/coloop/vocabulary/coloop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coloop-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coloop/data-model/coloop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coloop-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.coloop.ai/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/coloop/authentication/coloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coloop-authentication.yml
- group: design
  href: https://artifacts.apis.io/coloop/conformance/coloop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coloop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coloop/llms/coloop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coloop-llms.txt
- group: other
  href: https://artifacts.apis.io/coloop/a2a/coloop-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coloop-a2a.yml
- group: auth
  href: https://artifacts.apis.io/coloop/well-known/coloop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coloop-security.txt
- group: auth
  href: https://artifacts.apis.io/coloop/well-known/coloop-coloop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coloop-coloop-security.txt
- group: auth
  href: https://artifacts.apis.io/coloop/well-known/coloop-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coloop-app-security.txt
- group: agent
  href: https://artifacts.apis.io/coloop/well-known/coloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coloop-well-known.yml
- group: other
  href: https://artifacts.apis.io/coloop/hosts/coloop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coloop-hosts.yml
- group: other
  href: https://artifacts.apis.io/coloop/vendors/coloop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coloop-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.coloop.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://api.coloop.ai/docs/
- group: auth
  href: https://artifacts.apis.io/coloop/security/coloop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coloop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coloop/security/coloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coloop.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.coloop.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coloop.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coloop.ai/docs/api/getting-started
- group: start
  title: ''
  type: Login
  url: https://app.coloop.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coloop.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coloop.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.coloop.ai/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coloop.ai/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.coloop.ai/
coverage:
  checked: '2026-12-14'
  detail: Documentation is provided as HTML pages without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.coloop.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: CoLoop provides an AI‑powered qualitative research platform that helps teams analyze interviews, focus groups, surveys and community data. Founded in 2023 by Jack Bowen and Adrien Wald, the service offers features such as concept detection, evidence panels, multilingual transcription, and a collaborative memory layer. Over 400 research teams use CoLoop to accelerate insight generation while keeping humans in the loop and ensuring evidence‑backed results. The platform integrates with common tools, supports 100+ languages, and emphasizes data security and privacy.
image: https://cdn.coloop.ai/landing/social-card.png
json_schemas:
- name: GetV1OrganizationsOrganizationidProjectsResponse
  property_count: 8
  slug: coloop-get-v1-organizations-organizationid-projects-response
- name: PostV1OrganizationsOrganizationidProjectsProjectidTranscript
  property_count: 15
  slug: coloop-post-v1-organizations-organizationid-projects-projectid-transcript
- name: PostV1OrganizationsOrganizationidProjectsProjectidTranscript2
  property_count: 6
  slug: coloop-post-v1-organizations-organizationid-projects-projectid-transcript2
- name: PostV1OrganizationsOrganizationidProjectsRequest
  property_count: 3
  slug: coloop-post-v1-organizations-organizationid-projects-request
- name: PostV1OrganizationsOrganizationidProjectsResponse
  property_count: 7
  slug: coloop-post-v1-organizations-organizationid-projects-response
jsonld:
- class_count: 5
  name: Coloop Context
  property_count: 12
  slug: coloop-context
layout: provider
modified: '2026-12-14'
name: CoLoop
nav: Providers
network: true
overview: 'CoLoop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Qualitative Research, Data Analysis, and Software-as-a-Service.


  The CoLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoLoop''s developer surface includes authentication, changelog, API reference, engineering blog, documentation, getting-started guide, pricing, and 22 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: CoLoop API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: coloop-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 15.1
      score: 34.9
      weight: 0.15
    base: 39.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 42.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoLoop Authentication
  slug: coloop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CoLoop Domain Security
  slug: coloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CoLoop Vulnerability Disclosure
  slug: coloop-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: coloop
tags:
- Company
- Artificial Intelligence
- Qualitative Research
- Data Analysis
- Software-as-a-Service
website: https://coloop.ai/
---
