---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
- description: OpsMx provides an Active Defense and Remediation platform with API security and DevSecOps capabilities. Documentation is available at the OpsMx Docs site.
  name: OpsMx API
  slug: opsmx-api-2
- description: OpsMx API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: OpsMx API
  slug: opsmx-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/opsmx/plans/opsmx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opsmx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opsmx/rules/opsmx-rules.yml
  title: ''
  type: Spectral
  url: rules/opsmx-rules.yml
- group: design
  href: https://artifacts.apis.io/opsmx/json-ld/opsmx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opsmx-context.jsonld
- group: design
  href: https://artifacts.apis.io/opsmx/vocabulary/opsmx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opsmx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opsmx/data-model/opsmx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opsmx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/opsmx/changelog/opsmx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opsmx-changelog.yml
- group: auth
  href: https://artifacts.apis.io/opsmx/authentication/opsmx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opsmx-authentication.yml
- group: design
  href: https://artifacts.apis.io/opsmx/conformance/opsmx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opsmx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opsmx/llms/opsmx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opsmx-llms.txt
- group: agent
  href: https://artifacts.apis.io/opsmx/well-known/opsmx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opsmx-well-known.yml
- group: other
  href: https://artifacts.apis.io/opsmx/hosts/opsmx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opsmx-hosts.yml
- group: other
  href: https://artifacts.apis.io/opsmx/vendors/opsmx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opsmx-vendors.yml
- group: build
  href: https://artifacts.apis.io/opsmx/packages/opsmx-packages.yml
  title: ''
  type: SDKs
  url: packages/opsmx-packages.yml
- group: build
  href: https://artifacts.apis.io/opsmx/packages/opsmx-packages.yml
  title: ''
  type: Packages
  url: packages/opsmx-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opsmx.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opsmx.com/getting-started/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opsmx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpsMx
- group: auth
  href: https://artifacts.apis.io/opsmx/security/opsmx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opsmx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opsmx.com
coverage:
  checked: '2026-12-17'
  detail: Docs site https://docs.opsmx.com/ provides API information but no OpenAPI/AsyncAPI/GraphQL contract is publicly available.
  evidence:
  - status: 200
    url: https://docs.opsmx.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OpsMx provides an Active Defense and Remediation platform that helps enterprises continuously detect, diagnose, remediate, verify, and govern risk across the software lifecycle. Their solutions cover API security, software composition analysis, supply chain risk, AI security, and cloud security posture, delivering automated risk scoring, prioritization, and remediation for modern DevSecOps pipelines.
image: https://www.opsmx.com/wp-content/uploads/opsmx-og-1200x630.png
json_schemas:
- name: GetGateTokensUsertokenkensUsertokenResponse
  property_count: 1
  slug: opsmx-get-gate-tokens-usertokenkens-usertoken-response
- name: GetOssfScorecardBlobC22063E786C11F9Dd714D777A687Ff7C4599B600
  property_count: 1
  slug: opsmx-get-ossf-scorecard-blob-c22063-e786-c11-f9-dd714-d777-a687-ff7-c4599-b600
jsonld:
- class_count: 2
  name: Opsmx Context
  property_count: 2
  slug: opsmx-context
layout: provider
modified: '2026-12-17'
name: OpsMx
nav: Providers
network: true
overview: 'OpsMx is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, DevSecOps, API Management, and Cloud.


  The OpsMx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpsMx''s developer surface includes changelog, authentication, pricing, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: OpsMx Plans Pricing
  plan_count: 3
  slug: opsmx-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: OpsMx API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: opsmx-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 33.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 22.4
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 33.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpsMx Authentication
  slug: opsmx-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpsMx Domain Security
  slug: opsmx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opsmx
tags:
- Company
- Security
- DevSecOps
- API Management
- Cloud
website: https://www.opsmx.com
---
