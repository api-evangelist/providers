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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 17.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fleet Agentic Access
  operation_count: 4
  slug: fleetdm-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://rbx.cloud.fleetdm.com/
  baseurl_source: declared
  description: The Fleet API from Fleet, for fleet.
  name: Fleet Fleet API
  slug: fleetdm-fleet-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/fleetdm/agentic-access/fleetdm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fleetdm-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fleetdm/plans/fleetdm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fleetdm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fleetdm/rules/fleetdm-rules.yml
  title: ''
  type: Spectral
  url: rules/fleetdm-rules.yml
- group: design
  href: https://artifacts.apis.io/fleetdm/json-ld/fleetdm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fleetdm-context.jsonld
- group: design
  href: https://artifacts.apis.io/fleetdm/vocabulary/fleetdm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fleetdm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fleetdm/data-model/fleetdm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fleetdm-data-model.yml
- group: design
  href: https://artifacts.apis.io/fleetdm/conformance/fleetdm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fleetdm-conformance.yml
- group: other
  href: https://artifacts.apis.io/fleetdm/hosts/fleetdm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetdm-hosts.yml
- group: other
  href: https://artifacts.apis.io/fleetdm/vendors/fleetdm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetdm-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fleetdm.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fleetdm.com/
- group: auth
  title: ''
  type: Security
  url: https://fleetdm.com/handbook/it/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetdm.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://fleetdm.com/login
- group: other
  title: ''
  type: Leadership
  url: https://fleetdm.com/handbook/company/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://fleetdm.com/releases
- group: company
  title: ''
  type: Blog
  url: https://about.gitlab.com/blog/boring-solutions-faster-iteration/
- group: auth
  href: https://artifacts.apis.io/fleetdm/security/fleetdm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetdm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetdm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fleetdm.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fleetdm.com/docs/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://fleetdm.com/docs/get-started/why-fleet
- group: operate
  title: ''
  type: Support
  url: https://fleetdm.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://fleetdm.com/pricing
created: '2026-12-02'
description: Fleet provides an open source, cross‑platform endpoint management solution that lets organizations manage macOS, Windows, Linux, iOS, Android, and other devices from a single console. It offers real‑time visibility, patch management, configuration enforcement, and a powerful REST API plus webhooks for automation. Fleet is built on osquery, supports compliance reporting, and is designed for security‑focused teams needing scalable device governance across cloud and on‑prem environments.
image: https://fleetdm.com/images/fleet-cloud-city-1200x627@2x.png
json_schemas:
- name: TeamCreateRequest
  property_count: 3
  slug: fleetdm-team-create-request
- name: Team
  property_count: 5
  slug: fleetdm-team
jsonld:
- class_count: 2
  name: Fleetdm Context
  property_count: 5
  slug: fleetdm-context
layout: provider
modified: '2026-12-02'
name: Fleet
nav: Providers
network: true
overview: 'Fleet publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Fleet API. Tagged areas include Device Management, Mobile Device Management, Patch Management, Vulnerability Management, and endpoint governance.


  The Fleet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fleet''s developer surface includes changelog, engineering blog, documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
plans:
- name: Fleet Plans Pricing
  plan_count: 3
  slug: fleetdm-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Fleet API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: fleetdm-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 51.0
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 38.1
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fleetdm/fleetdm-2026-12-08T205837.png
security:
- kind: domain-security
  name: Fleet Domain Security
  slug: fleetdm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fleetdm
tags:
- Device Management
- Mobile Device Management
- Patch Management
- Vulnerability Management
- endpoint governance
- Cross-Platform
- Enterprise IT
website: https://fleetdm.com/
---
