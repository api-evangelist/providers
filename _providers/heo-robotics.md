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
  href: https://artifacts.apis.io/heo-robotics/hosts/heo-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heo-robotics-hosts.yml
- group: build
  href: https://artifacts.apis.io/heo-robotics/integrations/heo-robotics-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heo-robotics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heo-robotics/vendors/heo-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heo-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heo-robotics/security/heo-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heo-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heospace.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.heospace.com/stories
- group: company
  title: ''
  type: About
  url: https://www.heospace.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.heospace.com/resources/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heospace.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heospace.com/policy-html
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.heospace.com/responsible-disclosure-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/high-earth-orbit-robotics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/heospace
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCeNTo1I7PY8m1AANgzlm-xw
created: '2026-12-16'
description: HEO (High Earth Orbit Robotics Pty Ltd, formerly branded HEO Robotics) is a Sydney, Australia space intelligence company founded in 2016 and backed by Y Combinator. It operates a distributed Non-Earth Imaging network of cameras and partner satellites plus autonomous software, including its Tessera inspection platform, to observe, analyse and understand objects in orbit for space domain awareness, satellite inspection and in-orbit operations. It has offices in the USA, UK, Japan and France. No public API or developer documentation is published on its website.
image: https://cdn.prod.website-files.com/6ac4373a02dfa65773f69320/6affccc179b1d81ff88a5512_Open%20graph%20image.png
layout: provider
modified: '2026-12-16'
name: HEO
nav: Providers
network: true
overview: 'HEO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite Imagery, Space Domain Awareness, and Satellite Inspection.


  HEO''s developer surface includes YouTube channel and 13 more developer resources.'
plans:
- name: HEO Plans Pricing
  plan_count: 0
  slug: heo-robotics-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: HEO Rate Limits
  slug: heo-robotics-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 9.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HEO Domain Security
  slug: heo-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: heo-robotics
tags:
- Company
- Space
- Satellite Imagery
- Space Domain Awareness
- Satellite Inspection
- Aerospace
website: https://www.heospace.com/
---
