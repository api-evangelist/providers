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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/asocs/hosts/asocs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asocs-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asocscloud.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asocscloud.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://asocscloud.com/category/news/
- group: docs
  title: ''
  type: Documentation
  url: https://asocscloud.com/category/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.asocscloud.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asocscloud
- group: auth
  href: https://artifacts.apis.io/asocs/security/asocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asocs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asocscloud.com
- group: commercial
  href: https://artifacts.apis.io/asocs/terms/asocs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asocs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asocs/privacy/asocs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asocs-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/asocs/data-license/asocs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asocs-data-license.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on asocscloud.com or its subdomains.
  evidence:
  - status: 404
    url: https://asocscloud.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: ASOCS provides industrial digital transformation solutions, offering 5G‑enabled connectivity, generative AI for physical systems, and robust platforms like CYRUS® and HERMES to synchronize digital twins, autonomous machines, and processes across factories, ports, and logistics hubs.
layout: provider
modified: '2026-09-26'
name: Asocs
nav: Providers
network: true
overview: 'Asocs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial 5G, Private Networks, AI Positioning, AI Kits, and System Integrators.


  Asocs'' developer surface includes documentation and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asocs/asocs-2026-10-11T100542.png
security:
- kind: domain-security
  name: Asocs Domain Security
  slug: asocs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: asocs
tags:
- Industrial 5G
- Private Networks
- AI Positioning
- AI Kits
- System Integrators
website: https://asocscloud.com
---
