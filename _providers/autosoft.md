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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/autosoft/llms/autosoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autosoft-llms.txt
- group: agent
  href: https://artifacts.apis.io/autosoft/well-known/autosoft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autosoft-well-known.yml
- group: other
  href: https://artifacts.apis.io/autosoft/hosts/autosoft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autosoft-hosts.yml
- group: other
  href: https://artifacts.apis.io/autosoft/vendors/autosoft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autosoft-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.autosoftdms.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autosoftdms.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autosoftdms.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://autosoftdms.com/resource-center/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AutosoftDMS
- group: auth
  href: https://artifacts.apis.io/autosoft/security/autosoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autosoft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autosoftdms.com/
coverage:
  checked: '2026-11-16'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://autosoftdms.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Autosoft DMS provides dealership management system solutions, offering integrated CRM, inventory, service, parts, accounting, and analytics tools for automotive dealers. Their platform enables real-time data across locations, streamlines workflows, and enhances customer retention through customizable dashboards and secure integrations. Autosoft aims to improve dealership efficiency and profitability with a cloud‑based, scalable solution.
image: https://autosoftdms.com/wp-content/uploads/2024/11/Autosoft-DMS.jpg
layout: provider
modified: '2026-11-16'
name: Autosoft DMS
nav: Providers
network: true
overview: 'Autosoft DMS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Dealership, Management Software, and CRM.


  Autosoft DMS''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/autosoft/autosoft-2026-12-08T193425.png
security:
- kind: domain-security
  name: Autosoft DMS Domain Security
  slug: autosoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autosoft
tags:
- Company
- Automotive
- Dealership
- Management Software
- CRM
website: https://autosoftdms.com/
---
