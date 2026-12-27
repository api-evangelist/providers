---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: API documentation is hosted at docs.lvt.com but no machine‑readable contract was found; the docs are a JavaScript‑rendered single‑page app.
  name: LiveView Technologies API
  slug: liveview-technologies-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/liveviewtechnologies/plans/liveviewtechnologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveviewtechnologies-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lvt.com/
- group: agent
  href: https://artifacts.apis.io/liveviewtechnologies/llms/liveviewtechnologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liveviewtechnologies-llms.txt
- group: other
  href: https://artifacts.apis.io/liveviewtechnologies/hosts/liveviewtechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liveviewtechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/liveviewtechnologies/vendors/liveviewtechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liveviewtechnologies-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lvt.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lvt.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lvt.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.lvt.com/media
- group: company
  title: ''
  type: Blog
  url: https://www.lvt.com/blog
- group: auth
  href: https://artifacts.apis.io/liveviewtechnologies/security/liveviewtechnologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liveviewtechnologies-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/liveviewtechnologies/security/liveviewtechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveviewtechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lvt.com
created: '2026-12-06'
description: LiveView Technologies provides AI‑driven mobile security solutions for a wide range of industries, including retail, automotive, hospitality, healthcare, and public sector. Their platform offers rapidly deployable hardware and software to monitor and protect sites against theft, vandalism, and other threats, leveraging edge AI for real‑time detection and response. The company emphasizes scalable, cloud‑connected security that integrates with existing infrastructure and supports remote monitoring across multiple locations.
image: https://cdn.prod.website-files.com/674d649ddd92d4cd09236107/6848c7616683823ae0acc47c_a61093f6d3186e071147c4359eed84e2_lvt-open-graph-preview_v1.jpg
layout: provider
modified: '2026-12-06'
name: LiveView Technologies
nav: Providers
network: true
overview: 'LiveView Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, Mobile, and Surveillance.


  LiveView Technologies'' developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: LiveView Technologies Plans Pricing
  plan_count: 3
  slug: liveviewtechnologies-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveviewtechnologies/liveviewtechnologies-2026-12-08T225019.png
security:
- kind: domain-security
  name: LiveView Technologies Domain Security
  slug: liveviewtechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LiveView Technologies Trust Center
  slug: liveviewtechnologies-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: liveviewtechnologies
tags:
- Company
- Security
- Artificial Intelligence
- Mobile
- Surveillance
website: https://www.lvt.com
---
