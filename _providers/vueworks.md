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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: VUEWorks Agentic Access
  operation_count: 1
  slug: vueworks-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://developer.vueworks.com
  baseurl_source: declared
  description: The Asset API from VUEWorks — 1 operation(s) for asset.
  name: VUEWorks Asset API
  slug: vueworks-asset-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/vueworks/data-model/vueworks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vueworks-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vueworks/agentic-access/vueworks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vueworks-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vueworks/rules/vueworks-rules.yml
  title: ''
  type: Spectral
  url: rules/vueworks-rules.yml
- group: design
  href: https://artifacts.apis.io/vueworks/vocabulary/vueworks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vueworks-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vueworks/conformance/vueworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vueworks-conformance.yml
- group: other
  href: https://artifacts.apis.io/vueworks/hosts/vueworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vueworks-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vueworks/security/vueworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vueworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vueworks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vueworks.com/solutions/vueworks-overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vueworks.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://vueworks.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://vueworks.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://vueworks.com/support
- group: company
  title: ''
  type: Blog
  url: https://vueworks.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vueworks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vueworks.com/privacy
created: '2026-11-15'
description: VUEWorks provides enterprise asset management software that helps organizations manage infrastructure assets across their lifecycle. Built on a modern, mobile‑first platform, VUEWorks enables data‑driven decision making, scalable maintenance planning, and spatial visualization for utilities, municipalities, and large enterprises. With over 20 years of experience, the solution supports work order management, inspections, GIS integration, and real‑time reporting to improve operational efficiency and asset longevity.
json_schemas:
- name: vw.VueWorksApi.DataTransfer.Dtos.Asset.AssetDto
  property_count: 0
  slug: vueworks-vw-vue-works-api-data-transfer-dtos-asset-asset-dto
layout: provider
modified: '2026-11-15'
name: VUEWorks
nav: Providers
network: true
overview: 'VUEWorks publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Asset API. Tagged areas include Asset Management, Maintenance Management, Enterprise Software, Infrastructure, and Transportation.


  The VUEWorks catalog on APIs.io includes 1 Spectral governance ruleset.


  VUEWorks'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: VUEWorks API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: vueworks-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 53.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 39.3
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: VUEWorks Domain Security
  slug: vueworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vueworks
tags:
- Asset Management
- Maintenance Management
- Enterprise Software
- Infrastructure
- Transportation
website: https://vueworks.com/
---
