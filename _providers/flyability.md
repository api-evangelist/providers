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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flyability API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Flyability API
  slug: flyability-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/flyability/rules/flyability-rules.yml
  title: ''
  type: Spectral
  url: rules/flyability-rules.yml
- group: design
  href: https://artifacts.apis.io/flyability/vocabulary/flyability-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flyability-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/flyability/changelog/flyability-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flyability-changelog.yml
- group: design
  href: https://artifacts.apis.io/flyability/conformance/flyability-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flyability-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flyability/llms/flyability-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyability-llms.txt
- group: agent
  href: https://artifacts.apis.io/flyability/well-known/flyability-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flyability-well-known.yml
- group: other
  href: https://artifacts.apis.io/flyability/hosts/flyability-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flyability-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyability/vendors/flyability-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flyability-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flyability.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.flyability.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flyability.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.flyability.com/news/series-c
- group: company
  title: ''
  type: Blog
  url: https://www.flyability.com/blog/ndt
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledge.flyability.com/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flyability
- group: auth
  href: https://artifacts.apis.io/flyability/security/flyability-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyability-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flyability.com
coverage:
  checked: '2026-12-02'
  detail: Documentation is available as markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://knowledge.flyability.com/getting-started.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Flyability designs and manufactures collision‑tolerant drones for confined‑space inspection across industries such as oil & gas, maritime, power generation, chemicals, mining, and infrastructure. Their Elios drone platform enables safe, fast, and cost‑effective inspections in hazardous environments without risking equipment or personnel, offering payload options for gas detection, thermal imaging, and more. The company provides training, support, and a global reseller network to help customers deploy autonomous inspection solutions.
image: https://www.flyability.com/hubfs/Brand_Identity/Flyability%20Logo%20Package/1%20-%20Original/flyability_logo_original_color_with_spaces.jpg
layout: provider
modified: '2026-12-01'
name: Flyability
nav: Providers
network: true
overview: 'Flyability is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Drone, Inspection, Safety, Industrial, and Confined Space.


  The Flyability catalog on APIs.io includes 1 Spectral governance ruleset.


  Flyability''s developer surface includes changelog, support, engineering blog, getting-started guide, and 13 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Flyability API Rules
  rule_count: 30
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 5
  slug: flyability-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 23.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyability/flyability-2026-12-08T210221.png
security:
- kind: domain-security
  name: Flyability Domain Security
  slug: flyability-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyability
tags:
- Drone
- Inspection
- Safety
- Industrial
- Confined Space
website: https://www.flyability.com
---
