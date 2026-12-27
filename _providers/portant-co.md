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
    pagination_ratio: paginated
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Portant API provides programmatic access to document creation, workflow automation, and integration with HubSpot as described in the developer documentation.
  name: Portant API
  slug: portant-api
- baseURL: https://api.portant.co
  baseurl_source: declared
  description: 'Portant API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Portant API
  slug: portant-co-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/portant-co/plans/portant-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portant-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/portant-co/rules/portant-co-rules.yml
  title: ''
  type: Spectral
  url: rules/portant-co-rules.yml
- group: design
  href: https://artifacts.apis.io/portant-co/json-ld/portant-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portant-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/portant-co/vocabulary/portant-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portant-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/portant-co/data-model/portant-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portant-co-data-model.yml
- group: auth
  href: https://artifacts.apis.io/portant-co/security/portant-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/portant-co-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/portant-co/conformance/portant-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portant-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/portant-co/llms/portant-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portant-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/portant-co/well-known/portant-co-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portant-co-status-security.txt
- group: auth
  href: https://artifacts.apis.io/portant-co/well-known/portant-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portant-co-security.txt
- group: auth
  href: https://artifacts.apis.io/portant-co/well-known/portant-co-portant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portant-co-portant-security.txt
- group: auth
  href: https://artifacts.apis.io/portant-co/well-known/portant-co-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portant-co-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/portant-co/well-known/portant-co-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portant-co-app-security.txt
- group: agent
  href: https://artifacts.apis.io/portant-co/well-known/portant-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portant-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/portant-co/hosts/portant-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portant-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/portant-co/vendors/portant-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portant-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portant.co/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.portant.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portant.co/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.portant.co/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.portant.co/getting-started/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.portant.co/
- group: auth
  href: https://artifacts.apis.io/portant-co/security/portant-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/portant-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/portant-co/security/portant-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portant-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.portant.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.portant.co/pricing
coverage:
  checked: '2026-11-21'
  detail: Docs are served as a JavaScript‑rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.portant.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: 'Portant provides the #1 HubSpot app for automating sales documents. It enables teams to create quotes, proposals, contracts, and eSignatures directly from custom templates, streamlining the sales workflow and boosting efficiency for over 40,000 teams worldwide.'
image: https://www.portant.co/og-home.png
json_schemas:
- name: GetV0WorkflowsWorkflowidItemsResponse
  property_count: 2
  slug: portant-co-get-v0-workflows-workflowid-items-response
- name: GetWorkflowsResponse
  property_count: 2
  slug: portant-co-get-workflows-response
- name: PostV0WorkflowsRequest
  property_count: 1
  slug: portant-co-post-v0-workflows-request
- name: PostV0WorkflowsResponse
  property_count: 14
  slug: portant-co-post-v0-workflows-response
- name: PostV0WorkflowsWkfIdRequest
  property_count: 1
  slug: portant-co-post-v0-workflows-wkf-id-request
- name: PostV0WorkflowsWkfIdResponse
  property_count: 10
  slug: portant-co-post-v0-workflows-wkf-id-response
jsonld:
- class_count: 7
  name: Portant Co Context
  property_count: 27
  slug: portant-co-context
layout: provider
modified: '2026-11-21'
name: Portant
nav: Providers
network: true
overview: 'Portant is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HubSpot, Sales, Automation, and Documents.


  The Portant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Portant''s developer surface includes engineering blog, getting-started guide, documentation, pricing, and 22 more developer resources.'
plans:
- name: Portant Plans Pricing
  plan_count: 4
  slug: portant-co-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Portant API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: portant-co-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 31.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.85
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Portant Domain Security
  slug: portant-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Portant Vulnerability Disclosure
  slug: portant-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: portant-co
tags:
- Company
- HubSpot
- Sales
- Automation
- Documents
website: https://www.portant.co/
---
