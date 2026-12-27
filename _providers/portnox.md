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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Portnox provides Zero Trust Network Access and NAC services
  name: Portnox API
  slug: portnox-api-2
- baseURL: https://cloud.portnox.com
  baseurl_source: declared
  description: Portnox API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Portnox API
  slug: portnox-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/portnox/rules/portnox-rules.yml
  title: ''
  type: Spectral
  url: rules/portnox-rules.yml
- group: design
  href: https://artifacts.apis.io/portnox/json-ld/portnox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portnox-context.jsonld
- group: design
  href: https://artifacts.apis.io/portnox/vocabulary/portnox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portnox-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/portnox/data-model/portnox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portnox-data-model.yml
- group: operate
  href: https://artifacts.apis.io/portnox/changelog/portnox-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/portnox-changelog.yml
- group: design
  href: https://artifacts.apis.io/portnox/conformance/portnox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portnox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/portnox/llms/portnox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portnox-llms.txt
- group: agent
  href: https://artifacts.apis.io/portnox/well-known/portnox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portnox-well-known.yml
- group: other
  href: https://artifacts.apis.io/portnox/hosts/portnox-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/portnox-hosts.yml
- group: other
  href: https://artifacts.apis.io/portnox/vendors/portnox-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/portnox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portnox.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.portnox.com/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.portnox.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.portnox.com/partners/register-a-deal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portnox.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.portnox.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.portnox.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.portnox.com/topics/quick_start.html
- group: docs
  title: ''
  type: Documentation
  url: https://doc.portnox.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/portnox
- group: auth
  href: https://artifacts.apis.io/portnox/security/portnox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portnox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.portnox.com
created: '2026-12-19'
description: Portnox provides cloud‑native Network Access Control (NAC) and Zero Trust Network Access (ZTNA) solutions that secure enterprise networks, devices, and applications. Their platform offers real‑time risk‑based policies, passwordless authentication, and AI‑driven threat intelligence to protect distributed environments across on‑prem, SaaS, and hybrid deployments. Portnox serves thousands of organizations worldwide, delivering compliance automation, micro‑segmentation, and continuous access control for users, devices, and AI agents.
image: https://www.portnox.com/wp-content/uploads/2025/12/ocsp-tile.png
json_schemas:
- name: PostCloudportalbackendApiDeviceListRequest
  property_count: 1
  slug: portnox-post-cloudportalbackend-api-device-list-request
- name: PostIaApiV1Request
  property_count: 7
  slug: portnox-post-ia-api-v1-request
jsonld:
- class_count: 2
  name: Portnox Context
  property_count: 5
  slug: portnox-context
layout: provider
modified: '2026-12-19'
name: Portnox
nav: Providers
network: true
overview: 'Portnox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Network Security, Zero Trust, NAC, ZTNA, and Cloud.


  The Portnox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Portnox''s developer surface includes changelog, support, signup flow, pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Portnox API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: portnox-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 33.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.7
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Portnox Domain Security
  slug: portnox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: portnox
tags:
- Network Security
- Zero Trust
- NAC
- ZTNA
- Cloud
website: https://www.portnox.com
---
