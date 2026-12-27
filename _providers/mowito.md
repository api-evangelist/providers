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
  href: https://artifacts.apis.io/mowito/hosts/mowito-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mowito-hosts.yml
- group: other
  href: https://artifacts.apis.io/mowito/vendors/mowito-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mowito-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mowito/security/mowito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mowito-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mowito.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.mowito.ai/about-us
- group: docs
  title: ''
  type: APIReference
  url: https://www.mowito.ai/neuralpick
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mowito.ai/contact-us
- group: operate
  title: ''
  type: Support
  url: https://www.mowito.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.mowito.ai/news-media
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mowito.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mowito.ai/privacy
coverage:
  checked: '2026-12-22'
  detail: No public API documentation or machine‑readable spec was found; probing common OpenAPI URLs on the API host returned no content.
  evidence:
  - status: 0
    url: https://api.mowito.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: Mowito provides Vision AI software for robotic arms, enabling high‑precision assembly, inspection, and automation in manufacturing. Their NeuralPick technology delivers real‑time adaptation, fixture‑free handling, and ±200 micron accuracy, reducing inspection costs and accelerating deployment of flexible robotic solutions.
image: https://cdn.prod.website-files.com/61b318e08b693e2bd64e9a90/6ace3a1e6403cfd814046100_og-mowito.jpg
layout: provider
modified: '2026-12-22'
name: Mowito
nav: Providers
network: true
overview: 'Mowito is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Vision, Robotics, and Manufacturing.


  Mowito''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 6 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mowito Domain Security
  slug: mowito-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mowito
tags:
- Company
- Artificial Intelligence
- Vision
- Robotics
- Manufacturing
- Automation
website: https://www.mowito.ai
---
