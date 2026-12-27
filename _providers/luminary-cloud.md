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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/luminary-cloud/changelog/luminary-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/luminary-cloud-changelog.yml
- group: agent
  href: https://artifacts.apis.io/luminary-cloud/llms/luminary-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luminary-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/luminary-cloud/well-known/luminary-cloud-updates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/luminary-cloud-updates-security.txt
- group: auth
  href: https://artifacts.apis.io/luminary-cloud/well-known/luminary-cloud-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/luminary-cloud-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/luminary-cloud/well-known/luminary-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luminary-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/luminary-cloud/hosts/luminary-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luminary-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/luminary-cloud/vendors/luminary-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luminary-cloud-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.luminary.ai/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://luminary.ai/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.luminary.ai/en/collections/7291546-getting-started#main-content
- group: docs
  title: ''
  type: Documentation
  url: https://docs.luminary.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.luminary.ai/assets/favicon
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/luminary-cloud/security/luminary-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminary-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luminary.ai/
coverage:
  checked: '2026-12-15'
  detail: Documentation is publicly available but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.luminary.ai/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Luminary Cloud is a physics‑AI research lab and platform company that enables engineering teams to encode physical simulations into artificial intelligence models. The company provides a cloud‑based service for generating, training, and deploying large physics models across industries such as aerospace, automotive, defense, and electronics. Luminary Cloud’s platform accelerates product development by delivering high‑fidelity predictions in milliseconds, reducing the need for costly physical testing and speeding up design cycles.
image: https://luminary.ai/images/og-card.png
layout: provider
modified: '2026-12-15'
name: Luminary Cloud
nav: Providers
network: true
overview: 'Luminary Cloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Physics AI, Engineering, Aerospace, Automotive, and Defense.


  Luminary Cloud''s developer surface includes changelog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Luminary Cloud Domain Security
  slug: luminary-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: luminary-cloud
tags:
- Physics AI
- Engineering
- Aerospace
- Automotive
- Defense
- Electronics
- Industrial
- Platform
website: https://luminary.ai/
---
