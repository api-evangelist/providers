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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ezeep provides cloud printing API documented at the developer portal.
  name: ezeep API
  slug: ezeep-api
- baseURL: https://printapi.ezeep.com
  baseurl_source: declared
  description: 'ezeep API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: ezeep API
  slug: ezeep-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/ezeep-com/capabilities/ezeep-com-capability-edges.yml
  title: ezeep Business Capability Map
  type: CapabilityMap
  url: capabilities/ezeep-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ezeep-com/plans/ezeep-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezeep-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ezeep-com/rules/ezeep-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ezeep-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ezeep-com/json-ld/ezeep-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ezeep-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ezeep-com/vocabulary/ezeep-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ezeep-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ezeep-com/data-model/ezeep-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ezeep-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ezeep-com/conformance/ezeep-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ezeep-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ezeep-com/llms/ezeep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezeep-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ezeep-com/hosts/ezeep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezeep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezeep-com/vendors/ezeep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezeep-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ezeep-com/packages/ezeep-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ezeep-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ezeep-com/packages/ezeep-com-packages.yml
  title: ''
  type: Packages
  url: packages/ezeep-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ezeep.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://www.ezeep.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ezeep.com/free-trial/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ezeep.com/whats-new/ezeepjs-available-now
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ezeep
- group: auth
  href: https://artifacts.apis.io/ezeep-com/security/ezeep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezeep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ezeep.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ezeep.com/developers-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.ezeep.com/developers-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ezeep.com/free-trial
- group: operate
  title: ''
  type: Support
  url: https://support.ezeep.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.ezeep.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ezeep.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ezeep.com/legal
coverage:
  checked: '2026-11-07'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.ezeep.com/developers-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: 'ezeep-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.ezeep.com/hubfs/ezeep-platform-all-devices-manage.webp
json_schemas:
- name: PostPullprintReleaseRequest
  property_count: 2
  slug: ezeep-com-post-pullprint-release-request
- name: PostSfapiPrintRequest
  property_count: 3
  slug: ezeep-com-post-sfapi-print-request
- name: PostV1UsersRequest
  property_count: 3
  slug: ezeep-com-post-v1-users-request
jsonld:
- class_count: 3
  name: Ezeep Com Context
  property_count: 8
  slug: ezeep-com-context
layout: provider
modified: '2026-11-07'
name: ezeep
nav: Providers
network: true
overview: 'ezeep is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Printing, Print Management, and Remote Printing.


  The ezeep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ezeep''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: ezeep Plans Pricing
  plan_count: 4
  slug: ezeep-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: ezeep API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: ezeep-com-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 36.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 12.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 23.1
    developer_ergonomics: 46.5
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    conformance: first-party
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ezeep Domain Security
  slug: ezeep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ezeep-com
tags:
- Cloud Printing
- Print Management
- Remote Printing
website: https://www.ezeep.com/
---
