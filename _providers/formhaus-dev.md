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
    agent_skills: documented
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
    event_surface_described: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for Formhaus Cloud services, documented at https://formhaus.dev/api/definition
  name: Formhaus API
  slug: formhaus-api
- baseURL: https://api.formhaus.dev
  baseurl_source: declared
  description: Formhaus API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Formhaus API
  slug: formhaus-dev-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/formhaus-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formhaus-dev/rules/formhaus-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/formhaus-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/formhaus-dev/json-ld/formhaus-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formhaus-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/formhaus-dev/vocabulary/formhaus-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formhaus-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formhaus-dev/data-model/formhaus-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formhaus-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/formhaus-dev/conformance/formhaus-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formhaus-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formhaus-dev/llms/formhaus-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formhaus-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/formhaus-dev/well-known/formhaus-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formhaus-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/formhaus-dev/hosts/formhaus-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/formhaus-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/formhaus-dev/vendors/formhaus-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/formhaus-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/formhaus-dev/packages/formhaus-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/formhaus-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/formhaus-dev/packages/formhaus-dev-packages.yml
  title: ''
  type: Packages
  url: packages/formhaus-dev-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://formhaus.dev/cloud/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formhaus.dev/legal/terms
- group: start
  title: ''
  type: Sandbox
  url: https://formhaus.dev/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formhaus.dev/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://formhaus.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://formhaus.dev/guide
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.formhaus.cc/f/{form_id}`
- group: auth
  href: https://artifacts.apis.io/formhaus-dev/security/formhaus-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formhaus-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formhaus.dev/
coverage:
  checked: '2026-12-25'
  detail: Documentation is available at https://formhaus.dev/api/definition but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://formhaus.dev/api/definition
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Formhaus provides an open-source form builder for React, Vue, and native apps, allowing developers to define form logic in JSON and render it across platforms. It offers optional Formhaus Cloud services for hosting, submissions, and integrations, with extensive documentation, guides, and a public API for form definitions and cloud features.
image: https://formhaus.dev/og/home.jpg
json_schemas:
- name: GetFIdDefinitionResponse
  property_count: 1
  slug: formhaus-dev-get-fid-definition-response
- name: GetFIdFormResponse
  property_count: 4
  slug: formhaus-dev-get-fid-form-response
- name: PatchV1FormsIdRequest
  property_count: 1
  slug: formhaus-dev-patch-v1-forms-id-request
- name: PostFIdUploadsRequest
  property_count: 3
  slug: formhaus-dev-post-fid-uploads-request
- name: PostFIdUploadsResponse
  property_count: 5
  slug: formhaus-dev-post-fid-uploads-response
- name: PostV1FormsRequest
  property_count: 1
  slug: formhaus-dev-post-v1-forms-request
jsonld:
- class_count: 6
  name: Formhaus Dev Context
  property_count: 13
  slug: formhaus-dev-context
layout: provider
modified: '2026-12-24'
name: Formhaus
nav: Providers
network: true
overview: 'Formhaus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Forms, React, and Vue.


  The Formhaus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Formhaus'' developer surface includes sandbox, changelog, getting-started guide, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Formhaus API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 1
  slug: formhaus-dev-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 30.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.0
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Formhaus Domain Security
  slug: formhaus-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formhaus-dev
tags:
- Company
- Open Source
- Forms
- React
- Vue
website: https://formhaus.dev/
---
