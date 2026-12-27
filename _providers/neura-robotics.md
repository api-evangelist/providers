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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://neura-robotics.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://neura-robotics.com/feed/
- group: auth
  href: https://artifacts.apis.io/neura-robotics/security/neura-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neura-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neura-robotics.com/
- group: start
  title: Neuraverse Ecosystem
  type: Portal
  url: https://neuraverse.com/
- group: company
  title: ''
  type: Blog
  url: https://neura-robotics.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://neura-robotics.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neura-robotics/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neura-robotics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neura-robotics.com/terms/
- group: agent
  href: https://artifacts.apis.io/neura-robotics/llms/neura-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neura-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/neura-robotics/privacy/neura-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neura-robotics-privacy-policy.yml
created: '2026-07-17'
description: 'NEURA Robotics is a German deep-tech company building cognitive and humanoid robots for industry, business, and everyday life. It develops robots such as the 4NE-1 humanoid and the MAiRA, MiPA, LARA, and MAV cognitive cobots, powered by its proprietary AI system AURA. Its Neuraverse ecosystem is a connected platform and app marketplace that links robots, developers, and partners so AI models, applications, and hardware come together to make the robots smarter. NEURA Robotics is backed by HV Capital. As of this profile the company exposes no public, documented developer API: neuraverse.com is a gated single-page application portal, and no OpenAPI, developer documentation, or well-known discovery endpoints are published on its public surface.'
image: https://neura-robotics.com/wp-content/uploads/2026/02/4NE1_Working_2-1-scaled.webp
layout: provider
modified: '2026-10-06'
name: NEURA Robotics
nav: Providers
network: true
overview: 'NEURA Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Cognitive Robotics, and Artificial Intelligence.


  NEURA Robotics'' developer surface includes engineering blog, developer portal, support, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neura-robotics/neura-robotics-2026-08-07T185004.png
security:
- kind: domain-security
  name: NEURA Robotics Domain Security
  slug: neura-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neura-robotics
tags:
- Company
- Robotics
- Humanoid Robots
- Cognitive Robotics
- Artificial Intelligence
- Automation
- Deep Tech
- Cobots
website: https://neura-robotics.com/
---
