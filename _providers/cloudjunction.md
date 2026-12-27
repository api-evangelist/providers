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
  href: https://artifacts.apis.io/cloudjunction/well-known/cloudjunction-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudjunction-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudjunction/hosts/cloudjunction-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudjunction-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cloudjunction/security/cloudjunction-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudjunction-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudjunction.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloudjunction.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudjunction.cloud/
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudjunction.cloud/apps
- group: operate
  title: ''
  type: Support
  url: https://cloudjunction.cloud/contact
- group: company
  title: ''
  type: Blog
  url: https://cloudjunction.cloud/blogs
created: '2026-10-19'
description: CloudJunction provides an AI‑driven integration platform that connects data sources and applications without code. It offers pre‑built agents for Salesforce, ERP systems, and other enterprise tools, enabling real‑time data access, automation, and AI‑powered insights. The platform includes training, certified advisors, and a marketplace of native apps to accelerate digital transformation for businesses of all sizes.
image: https://cloudjunction.cloud/wp-content/uploads/2026/04/cloudjunction-e1770967670204.png
layout: provider
modified: '2026-10-19'
name: CloudJunction
nav: Providers
network: true
overview: 'CloudJunction is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Integration, Automation, and Salesforce.


  CloudJunction''s developer surface includes documentation, getting-started guide, support, engineering blog, and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 12.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudjunction/cloudjunction-2026-11-03T124523.png
security:
- kind: domain-security
  name: CloudJunction Domain Security
  slug: cloudjunction-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudjunction
tags:
- Company
- Artificial Intelligence
- Integration
- Automation
- Salesforce
website: https://cloudjunction.cloud/
---
