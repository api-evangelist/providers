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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: na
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Intuned provides a unified API for browser‑based automation, data extraction and integration tasks. Documentation is available at the client‑apis overview page.
  name: Intuned API
  slug: intuned-api-2
- description: Intuned API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Intuned API
  slug: intuned-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/intuned/plans/intuned-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intuned-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intuned/rules/intuned-rules.yml
  title: ''
  type: Spectral
  url: rules/intuned-rules.yml
- group: design
  href: https://artifacts.apis.io/intuned/json-ld/intuned-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intuned-context.jsonld
- group: design
  href: https://artifacts.apis.io/intuned/vocabulary/intuned-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intuned-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intuned/data-model/intuned-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intuned-data-model.yml
- group: build
  href: https://artifacts.apis.io/intuned/cli/intuned-cli.yml
  title: ''
  type: CLI
  url: cli/intuned-cli.yml
- group: auth
  href: https://artifacts.apis.io/intuned/authentication/intuned-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intuned-authentication.yml
- group: design
  href: https://artifacts.apis.io/intuned/conformance/intuned-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intuned-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intuned/llms/intuned-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intuned-llms.txt
- group: other
  href: https://artifacts.apis.io/intuned/a2a/intuned-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/intuned-a2a.yml
- group: agent
  href: https://artifacts.apis.io/intuned/well-known/intuned-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intuned-well-known.yml
- group: other
  href: https://artifacts.apis.io/intuned/hosts/intuned-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intuned-hosts.yml
- group: other
  href: https://artifacts.apis.io/intuned/vendors/intuned-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intuned-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.intunedhq.com/docs/06-resources/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.intunedhq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.intunedhq.com/docs/06-resources/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://intunedhq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://intunedhq.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://intunedhq.com/docs/main/00-getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intunedhq.com/
- group: auth
  href: https://artifacts.apis.io/intuned/security/intuned-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intuned-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intunedhq.com
created: '2026-12-17'
description: Intuned provides AI‑powered integration services that automate data extraction and actions on websites and services lacking public APIs. Their platform builds and runs browser‑based scrapers, handles authentication, captchas, and session management, and offers a unified API for customers to request reliable integrations at scale. Intuned targets back‑office automation, data migration, and custom workflow automation for enterprises, delivering monitoring, logging, and self‑healing capabilities to keep integrations running.
image: https://intunedhq.com/og_image_v2.png
json_schemas:
- name: GetApiV1WorkspaceWorkspaceidProjectsProjectnameJobsJobidResp
  property_count: 12
  slug: intuned-get-api-v1-workspace-workspaceid-projects-projectname-jobs-jobid-resp
- name: GetApiV1WorkspaceWorkspaceidProjectsProjectnameJobsResponse
  property_count: 17
  slug: intuned-get-api-v1-workspace-workspaceid-projects-projectname-jobs-response
- name: GetWorkspaceWorkspaceidProjectsProjectnameJobsJobidResponse
  property_count: 12
  slug: intuned-get-workspace-workspaceid-projects-projectname-jobs-jobid-response
- name: GetWorkspaceWorkspaceidProjectsProjectnameJobsResponse
  property_count: 4
  slug: intuned-get-workspace-workspaceid-projects-projectname-jobs-response
- name: PostWorkspaceidProjectsProjectnameJobsRequest
  property_count: 8
  slug: intuned-post-workspaceid-projects-projectname-jobs-request
- name: PutWorkspaceidProjectsProjectnameJobsJobidRequest
  property_count: 5
  slug: intuned-put-workspaceid-projects-projectname-jobs-jobid-request
jsonld:
- class_count: 20
  name: Intuned Context
  property_count: 25
  slug: intuned-context
layout: provider
modified: '2026-12-17'
name: Intuned
nav: Providers
network: true
overview: 'Intuned is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Artificial Intelligence, Automation, and Web Scraping.


  The Intuned catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Intuned''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Intuned Plans Pricing
  plan_count: 4
  slug: intuned-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Intuned API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: intuned-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 38.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 39.4
  provenance:
    conformance: first-party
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Intuned Authentication
  slug: intuned-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Intuned Domain Security
  slug: intuned-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: intuned
tags:
- Company
- Integration
- Artificial Intelligence
- Automation
- Web Scraping
website: https://intunedhq.com
---
