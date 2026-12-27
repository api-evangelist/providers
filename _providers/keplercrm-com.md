---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Kepler CRM API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kepler CRM API
  slug: keplercrm-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/keplercrm-com/capabilities/keplercrm-com-capability-edges.yml
  title: Kepler CRM Business Capability Map
  type: CapabilityMap
  url: capabilities/keplercrm-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/keplercrm-com/plans/keplercrm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keplercrm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keplercrm-com/rules/keplercrm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/keplercrm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/keplercrm-com/json-ld/keplercrm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keplercrm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/keplercrm-com/vocabulary/keplercrm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keplercrm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keplercrm-com/data-model/keplercrm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keplercrm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/keplercrm-com/conformance/keplercrm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keplercrm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keplercrm-com/llms/keplercrm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keplercrm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/keplercrm-com/well-known/keplercrm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keplercrm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/keplercrm-com/hosts/keplercrm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keplercrm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keplercrm-com/vendors/keplercrm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keplercrm-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://keplercrm.com/support/changelog/
- group: auth
  href: https://artifacts.apis.io/keplercrm-com/security/keplercrm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keplercrm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keplercrm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://keplercrm.com/demo/
- group: operate
  title: ''
  type: Support
  url: https://keplercrm.com/support/
- group: company
  title: ''
  type: Blog
  url: https://keplercrm.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://keplercrm.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keplercrm.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keplercrm.com/privacy/
created: '2026-11-13'
description: Kepler CRM is an AI‑powered recruitment CRM designed for staffing agencies. It offers features such as AI‑assisted candidate matching, automated CV parsing, meeting recording, pipeline management, revenue reporting, and a public job board. The platform emphasizes data privacy, GDPR and PDPA compliance, and provides secure API and MCP access for integrations. It supports bulk CV imports, LinkedIn extensions, and customizable workflows, aiming to streamline agency recruitment processes while keeping data under the client’s control.
image: https://keplercrm.com/img/og.png
json_schemas:
- name: PostPortalSlugJobsJobslugApplyRequest
  property_count: 12
  slug: keplercrm-com-post-portal-slug-jobs-jobslug-apply-request
jsonld:
- class_count: 1
  name: Keplercrm Com Context
  property_count: 12
  slug: keplercrm-com-context
layout: provider
modified: '2026-11-13'
name: Kepler CRM
nav: Providers
network: true
overview: 'Kepler CRM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, CRM, and Staffing.


  The Kepler CRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kepler CRM''s developer surface includes changelog, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Kepler CRM Plans Pricing
  plan_count: 3
  slug: keplercrm-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Kepler CRM API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: keplercrm-com-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 30.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 20.7
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keplercrm-com/keplercrm-com-2026-12-08T222625.png
security:
- kind: domain-security
  name: Kepler CRM Domain Security
  slug: keplercrm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keplercrm-com
tags:
- Company
- Artificial Intelligence
- Recruiting
- CRM
- Staffing
website: https://keplercrm.com/
---
