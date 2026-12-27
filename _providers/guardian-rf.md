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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/guardian-rf/hosts/guardian-rf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guardian-rf-hosts.yml
- group: build
  href: https://artifacts.apis.io/guardian-rf/integrations/guardian-rf-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/guardian-rf-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/guardian-rf/vendors/guardian-rf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guardian-rf-vendors.yml
- group: auth
  href: https://artifacts.apis.io/guardian-rf/security/guardian-rf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guardian-rf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.guardianrf.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guardianrf.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.guardianrf.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.guardianrf.com/about/press-releases
- group: company
  title: ''
  type: News
  url: https://www.guardianrf.com/about/news
- group: other
  title: ''
  type: Leadership
  url: https://www.guardianrf.com/about/team
- group: company
  title: ''
  type: Partners
  url: https://www.guardianrf.com/about/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/guardian-rf
- group: company
  title: ''
  type: Jobs
  url: https://www.ycombinator.com/companies/guardian-rf/jobs
created: '2026-12-16'
description: Guardian RF (Guardian RF Corporation) builds passive radiofrequency drone intelligence for defense, critical infrastructure and public safety. Its Scout, Scout-X and Full Spectrum sensors detect, classify and geolocate drones and their pilots across low-altitude airspace with no emissions, feeding an intelligence platform the company describes as API-first for integration, reporting and data sharing with existing security and aviation workflows. It publishes no public API documentation. Backed by Y Combinator.
image: https://www.guardianrf.com/images/logo-symbol-grey.png
layout: provider
modified: '2026-12-17'
name: Guardian RF
nav: Providers
network: true
overview: 'Guardian RF is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drone Detection, Counter-UAS, Radio Frequency, and Airspace Security.


  Guardian RF''s developer surface includes product news and 12 more developer resources.'
plans:
- name: Guardian RF Plans Pricing
  plan_count: 0
  slug: guardian-rf-plans-pricing
random_paper: 24
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Guardian RF Domain Security
  slug: guardian-rf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guardian-rf
tags:
- Company
- Drone Detection
- Counter-UAS
- Radio Frequency
- Airspace Security
- Defense
- Public Safety
- Critical Infrastructure
website: https://www.guardianrf.com/
---
