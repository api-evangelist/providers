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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    operation_distinctiveness: false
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
  score: 31.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Silent Push API provides threat intelligence data integration. Base URL: https://api.silentpush.com/api/v1/merge-api/.'
  name: Silent Push API
  slug: silent-push-api
- description: Silent Push API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Silent Push API
  slug: hyasinfosec-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/hyasinfosec/capabilities/hyasinfosec-capability-edges.yml
  title: Silent Push Business Capability Map
  type: CapabilityMap
  url: capabilities/hyasinfosec-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/hyasinfosec/rules/hyasinfosec-rules.yml
  title: ''
  type: Spectral
  url: rules/hyasinfosec-rules.yml
- group: design
  href: https://artifacts.apis.io/hyasinfosec/vocabulary/hyasinfosec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyasinfosec-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/hyasinfosec/cli/hyasinfosec-cli.yml
  title: ''
  type: CLI
  url: cli/hyasinfosec-cli.yml
- group: design
  href: https://artifacts.apis.io/hyasinfosec/conformance/hyasinfosec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyasinfosec-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hyasinfosec/llms/hyasinfosec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyasinfosec-llms.txt
- group: agent
  href: https://artifacts.apis.io/hyasinfosec/well-known/hyasinfosec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyasinfosec-well-known.yml
- group: other
  href: https://artifacts.apis.io/hyasinfosec/hosts/hyasinfosec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyasinfosec-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyasinfosec/vendors/hyasinfosec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyasinfosec-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.silentpush.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.silentpush.com/about-us/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.silentpush.com/team/tim-dawson/
- group: company
  title: ''
  type: Blog
  url: https://www.silentpush.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.silentpush.com/docs/onboarding-1
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silentpush.com/
- group: auth
  href: https://artifacts.apis.io/hyasinfosec/security/hyasinfosec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyasinfosec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silentpush.com
coverage:
  checked: '2026-12-03'
  detail: API documentation is served as HTML pages requiring login, with no machine‑readable OpenAPI spec available.
  evidence:
  - status: 200
    url: https://api.silentpush.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-12-03'
description: Silent Push offers a preemptive cyber defense platform that continuously maps internet relationships and attacker infrastructure to generate Indicators of Future Attack (IOFA). The platform delivers data on domains, IPs, and services in setup or staging phases, allowing security teams to act before threats are weaponized. It integrates with existing security tools such as SIEM, SOAR, TIP, and firewalls, and serves organizations in financial services, government, healthcare, retail, energy, and manufacturing.
image: https://www.silentpush.com/wp-content/uploads/2026/12/hero-image-thumbnail.jpg
layout: provider
modified: '2026-12-03'
name: Silent Push
nav: Providers
network: true
overview: 'Silent Push is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cyber Defense, Threat Intelligence, Attack Surface Monitoring, Infrastructure Monitoring, and Supply Chain Risk.


  The Silent Push catalog on APIs.io includes 1 Spectral governance ruleset.


  Silent Push''s developer surface includes CLI, support, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Silent Push API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: hyasinfosec-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 17.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyasinfosec/hyasinfosec-2026-12-08T215539.png
security:
- kind: domain-security
  name: Silent Push Domain Security
  slug: hyasinfosec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyasinfosec
tags:
- Cyber Defense
- Threat Intelligence
- Attack Surface Monitoring
- Infrastructure Monitoring
- Supply Chain Risk
- Security Operations
- Financial Services
- Government
website: https://www.silentpush.com
---
