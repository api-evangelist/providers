---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.invisible.ai/
- group: company
  title: ''
  type: About
  url: https://www.invisible.ai/company/
- group: company
  title: ''
  type: Blog
  url: https://www.invisible.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.invisible.ai/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invisible-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invisible.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invisible.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.invisible.ai/security-privacy/
- group: auth
  href: https://artifacts.apis.io/invisible-ai/security/invisible-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invisible-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/invisible-ai/terms/invisible-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/invisible-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/invisible-ai/privacy/invisible-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/invisible-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/invisible-ai/eligibility/invisible-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/invisible-ai-eligibility.yml
created: '2026-07-17'
description: Invisible AI is a next-generation computer vision company delivering a Vision Execution System (VES) for manufacturing. NVIDIA Jetson-powered edge devices with Intel RealSense 3D depth cameras and on-device SSD storage mount to existing factory infrastructure and, within hours, encode and segment the production floor in real time. The no-code, edge-based platform captures 100% of production cycles across every station without wearables, operator disruption, or cloud integration, then analyzes human motion and objects to surface cycle-time variability, process drift, quality escapes, and safety/ergonomics risk. Founded in 2018 by autonomous-vehicle veterans and backed by Sierra Ventures, it serves automotive and aerospace OEMs including Toyota, Ford, General Motors, BMW, Mercedes-Benz, and Nissan. Invisible AI publishes no public API or developer platform today; this profile captures its company identity, security posture, and public web surface for the API Evangelist network.
image: https://www.invisible.ai/og-image.png
layout: provider
modified: '2026-07-19'
name: Invisible AI
nav: Providers
network: true
overview: 'Invisible AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Manufacturing, and Edge AI.


  Invisible AI''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invisible-ai/invisible-ai-2026-07-25T222747.png
security:
- kind: domain-security
  name: Invisible AI Domain Security
  slug: invisible-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: invisible-ai
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Manufacturing
- Edge AI
- Industry 4.0
- Automotive
- Aerospace
- Machine Vision
website: https://www.invisible.ai/
---
