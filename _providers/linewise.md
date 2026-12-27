---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/linewise/vendors/linewise-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linewise-vendors.yml
- group: other
  href: https://artifacts.apis.io/linewise/hosts/linewise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linewise-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.linewise.io/
- group: auth
  href: https://artifacts.apis.io/linewise/security/linewise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linewise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linewise.io/
- group: company
  title: ''
  type: Blog
  url: https://linewise.io/research/
- group: operate
  title: ''
  type: Contact
  url: https://linewise.io/contact/
- group: company
  title: ''
  type: Careers
  url: https://linewise.io/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linewise.io/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vision-lab-ai/
coverage:
  checked: '2026-12-23'
  detail: linewise.io publishes only marketing, research, careers, contact and privacy pages with no API, docs or developer link, and its app.linewise.io / dev.linewise.io hosts serve a 623-byte JavaScript app shell with no published contract; contract discovery on api., app., dev. and the apex found no OpenAPI, AsyncAPI, GraphQL or MCP.
  evidence:
  - status: 200
    url: https://linewise.io/
  - status: 200
    url: https://app.linewise.io/
  - status: 200
    url: https://dev.linewise.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Linewise is a San Francisco company, backed by Y Combinator, that builds an industrial data layer for physical AI. It captures how physical things are made, from first design through machining to final assembly, recording engineering intent and operator skill on real factory lines with site agreements and participant consent, and delivers that as provenance-tracked training data for frontier AI and robotics models. Engagements start with a sample and a technical conversation; no public API or developer portal is published.
image: https://linewise.io/assets/images/og-rsi.jpg
layout: provider
modified: '2026-12-23'
name: Linewise
nav: Providers
network: true
overview: 'Linewise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Manufacturing, and Training Data.


  Linewise''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Linewise Plans Pricing
  plan_count: 0
  slug: linewise-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Linewise Rate Limits
  slug: linewise-rate-limits
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Linewise Domain Security
  slug: linewise-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linewise
tags:
- Company
- Artificial Intelligence
- Robotics
- Manufacturing
- Training Data
- Industrial Data
- Physical AI
website: https://linewise.io/
---
