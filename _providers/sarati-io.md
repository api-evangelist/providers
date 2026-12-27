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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Sarati platform, documented at the developer portal.
  name: Sarati API
  slug: sarati-api
- description: Sarati API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Sarati API
  slug: sarati-io-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/sarati-io/rules/sarati-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sarati-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sarati-io/json-ld/sarati-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sarati-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/sarati-io/vocabulary/sarati-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sarati-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sarati-io/data-model/sarati-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sarati-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/sarati-io/conventions/sarati-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sarati-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/sarati-io/conventions/sarati-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sarati-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sarati-io/authentication/sarati-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sarati-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/sarati-io/conformance/sarati-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sarati-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sarati-io/llms/sarati-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sarati-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sarati-io/well-known/sarati-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sarati-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sarati-io/hosts/sarati-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sarati-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sarati-io/vendors/sarati-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sarati-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/saratihq/sarati/security/advisories/new
- group: auth
  href: https://artifacts.apis.io/sarati-io/security/sarati-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sarati-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sarati.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sarati.io/
- group: company
  title: ''
  type: Blog
  url: https://sarati.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saratihq
- group: start
  title: ''
  type: SignUp
  url: https://try.sarati.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sarati.io/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sarati.io/legal/terms/
coverage:
  checked: '2026-12-24'
  detail: Documentation is publicly accessible but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://docs.sarati.io/openapi.json
  - status: 404
    url: https://docs.sarati.io/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Sarati provides self‑hosted workflow automation with version control. Users can point an MCP client such as Claude Code at Sarati to run workflows on a branch, test them, and open a review with a field‑level diff. No agent tool can merge or promote; a person does. The platform offers a canvas for building automations, version‑controlled pipelines, and integration with AI composers, all hosted on the company’s own domain.
image: https://sarati.io/assets/og-promo.jpg
json_schemas:
- name: GetApiOrgsResponse
  property_count: 1
  slug: sarati-io-get-api-orgs-response
- name: PostApiApiKeysRevokeByIdempotencyKeyRequest
  property_count: 1
  slug: sarati-io-post-api-api-keys-revoke-by-idempotency-key-request
- name: PostApiAuthSessionReverifyRequest
  property_count: 3
  slug: sarati-io-post-api-auth-session-reverify-request
- name: PostApiAuthSessionReverifyResponse
  property_count: 1
  slug: sarati-io-post-api-auth-session-reverify-response
- name: PostApiDeployRequest
  property_count: 2
  slug: sarati-io-post-api-deploy-request
- name: PostApiDeployResponse
  property_count: 2
  slug: sarati-io-post-api-deploy-response
jsonld:
- class_count: 9
  name: Sarati Io Context
  property_count: 12
  slug: sarati-io-context
layout: provider
modified: '2026-12-24'
name: Sarati
nav: Providers
network: true
overview: 'Sarati is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Workflow Automation, Version Control, Self-Hosted, open‑core, and MCP client.


  The Sarati catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sarati''s developer surface includes authentication, documentation, engineering blog, signup flow, and 17 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Sarati API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: sarati-io-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 27.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sarati Authentication
  slug: sarati-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sarati Domain Security
  slug: sarati-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sarati-io
tags:
- Workflow Automation
- Version Control
- Self-Hosted
- open‑core
- MCP client
website: https://sarati.io/
---
