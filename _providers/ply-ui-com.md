---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: half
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Ply UI components and services as documented on the Ply UI website.
  name: Ply UI API
  slug: ply-ui-api
- baseURL: https://mcp.ply-ui.com
  baseurl_source: declared
  description: 'Ply API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Ply API
  slug: ply-ui-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/ply-ui-com/plans/ply-ui-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ply-ui-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ply-ui-com/rules/ply-ui-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ply-ui-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ply-ui-com/json-ld/ply-ui-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ply-ui-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ply-ui-com/vocabulary/ply-ui-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ply-ui-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ply-ui-com/data-model/ply-ui-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ply-ui-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/ply-ui-com/cli/ply-ui-com-cli.yml
  title: ''
  type: CLI
  url: cli/ply-ui-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/ply-ui-com/changelog/ply-ui-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ply-ui-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/ply-ui-com/conformance/ply-ui-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ply-ui-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ply-ui-com/llms/ply-ui-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ply-ui-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ply-ui-com/well-known/ply-ui-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ply-ui-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ply-ui-com/hosts/ply-ui-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ply-ui-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ply-ui-com/vendors/ply-ui-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ply-ui-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://ply-ui.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://ply-ui.com/blocks/media/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ply-ui.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://ply-ui.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://ply-ui.com/getting-started/
- group: auth
  href: https://artifacts.apis.io/ply-ui-com/security/ply-ui-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ply-ui-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ply-ui.com/
coverage:
  checked: '2026-11-21'
  detail: Docs are public but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found despite probing known endpoints.
  evidence:
  - status: 0
    url: https://api.ply-ui.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: 'ply-ui-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://ply-ui.com/assets/seo/og-default.png
json_schemas:
- name: GetWellKnownOauthProtectedResourceResponse
  property_count: 7
  slug: ply-ui-com-get-well-known-oauth-protected-resource-response
- name: PostAgentIdentityResponse
  property_count: 1
  slug: ply-ui-com-post-agent-identity-response
- name: PostOauth2RevokeResponse
  property_count: 1
  slug: ply-ui-com-post-oauth2-revoke-response
- name: PostOauth2TokenResponse
  property_count: 1
  slug: ply-ui-com-post-oauth2-token-response
jsonld:
- class_count: 4
  name: Ply Ui Com Context
  property_count: 8
  slug: ply-ui-com-context
layout: provider
modified: '2026-11-21'
name: Ply
nav: Providers
network: true
overview: 'Ply is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Components, Templates, Angular, Tailwind, and UI Library.


  The Ply catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ply''s developer surface includes CLI, changelog, pricing, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Ply Plans Pricing
  plan_count: 8
  slug: ply-ui-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Ply API Rules
  rule_count: 35
  severity_counts:
    error: 31
    hint: 0
    info: 3
    warn: 1
  slug: ply-ui-com-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 18.4
      score: 5.7
      weight: 0.15
    base: 27.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.69
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ply Domain Security
  slug: ply-ui-com-domain-security
  summary_line: TLSv1.3
slug: ply-ui-com
tags:
- Components
- Templates
- Angular
- Tailwind
- UI Library
- CLI
- Pro License
website: https://ply-ui.com/
---
