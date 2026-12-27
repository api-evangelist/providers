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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for Travefy platform, documented at the developer portal.
  name: Travefy API
  slug: travefy-api-2
- baseURL: https://api.travefy.com
  baseurl_source: declared
  description: 'Travefy API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Travefy API
  slug: travefy-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/travefy/plans/travefy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travefy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/travefy/rules/travefy-rules.yml
  title: ''
  type: Spectral
  url: rules/travefy-rules.yml
- group: design
  href: https://artifacts.apis.io/travefy/json-ld/travefy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/travefy-context.jsonld
- group: design
  href: https://artifacts.apis.io/travefy/vocabulary/travefy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/travefy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/travefy/data-model/travefy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/travefy-data-model.yml
- group: design
  href: https://artifacts.apis.io/travefy/conformance/travefy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/travefy-conformance.yml
- group: other
  href: https://artifacts.apis.io/travefy/hosts/travefy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travefy-hosts.yml
- group: other
  href: https://artifacts.apis.io/travefy/vendors/travefy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/travefy-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://travefy.com/support
- group: auth
  href: https://artifacts.apis.io/travefy/security/travefy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travefy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travefy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.travefy.com/
- group: company
  title: ''
  type: Blog
  url: https://travefy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://travefy.com/plans/pricing
- group: start
  title: ''
  type: SignUp
  url: https://lp.travefy.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travefy.com/company/terms-of-use-privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travefy.com/company/terms-of-use-privacy-policy
coverage:
  checked: '2026-11-09'
  detail: Developer portal pages are rendered JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.travefy.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Travefy provides travel software solutions for agents and agencies, offering tools for creating proposals, itineraries, CRM, and marketing. Their platform streamlines trip planning, client communication, and payment processing, aiming to simplify the travel business and enhance client experiences. With a free 10‑day trial, they target travel professionals seeking an integrated, user‑friendly solution.
image: https://48904401.fs1.hubspotusercontent-na1.net/hubfs/48904401/Webflow/travefy-open-graph-main.png
json_schemas:
- name: PostAuthTokenbasedloginRequest
  property_count: 2
  slug: travefy-post-auth-tokenbasedlogin-request
jsonld:
- class_count: 1
  name: Travefy Context
  property_count: 2
  slug: travefy-context
layout: provider
modified: '2026-11-09'
name: Travefy
nav: Providers
network: true
overview: 'Travefy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Software, Software-as-a-Service, Agency, and CRM.


  The Travefy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Travefy''s developer surface includes support, engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: Travefy Plans Pricing
  plan_count: 4
  slug: travefy-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Travefy API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: travefy-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 29.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Travefy Domain Security
  slug: travefy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travefy
tags:
- Travel
- Software
- Software-as-a-Service
- Agency
- CRM
website: https://travefy.com/
---
