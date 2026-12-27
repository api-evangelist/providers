---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hivemind Enterprise is Shield AI's partner-facing autonomy SDK for developing, evaluating, testing, and deploying mission autonomy onto heterogeneous robotic platforms. It bundles EdgeOS runtime middl
  name: Hivemind Enterprise SDK
  slug: hivemind-enterprise
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/shield-ai/plans/shield-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shield-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shield-ai/rate-limits/shield-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shield-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shield-ai/finops/shield-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/shield-ai-finops.yml
- group: auth
  href: https://artifacts.apis.io/shield-ai/security/shield-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shield-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shield-ai/security/shield-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shield-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shield.ai/
- group: other
  title: ''
  type: Hivemind
  url: https://shield.ai/hivemind/
- group: other
  title: ''
  type: HivemindEnterprise
  url: https://shield.ai/enterprise/
- group: other
  title: ''
  type: EdgeOS
  url: https://shield.ai/edge-os/
- group: other
  title: ''
  type: Products
  url: https://shield.ai/products/
- group: company
  title: ''
  type: Careers
  url: https://shield.ai/careers/
- group: company
  title: ''
  type: Blog
  url: https://shield.ai/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shield-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/shieldaitech
created: '2026-05-23'
description: 'Shield AI builds autonomous defense systems anchored by Hivemind, an AI-powered autonomy stack that pilots aircraft and robotic platforms without GPS or communications. Hardware products include the V-BAT vertical-takeoff ISR aircraft, the Nova quadcopter, and the announced X-BAT AI-piloted VTOL fighter. Hivemind itself is delivered as a layered platform: EdgeOS (real-time C++ autonomy middleware), Pilot (autonomy behavior catalog), Forge (autonomy factory for build, sim, and test), and Commander (C2 and fleet integration). In 2025 Shield AI introduced Hivemind Enterprise, a partner-facing SDK for building, evaluating, testing, and deploying mission autonomy on customer platforms. There is no public, self-service API; access to Hivemind SDKs and developer tooling is gated through partnership and is subject to U.S. export controls (ITAR/EAR).'
finops:
- has_sources: false
  method: generated
  name: Shield AI Finops
  primary_unit: ''
  service_category: API
  slug: shield-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shield-ai.png
layout: provider
modified: '2026-05-23'
name: Shield AI
nav: Providers
network: true
overview: 'Shield AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Autonomy, Hivemind, EdgeOS, and Robotics.


  Shield AI''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Shield AI Plans Pricing
  plan_count: 1
  slug: shield-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Shield AI Rate Limits
  slug: shield-ai-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shield-ai/shield-ai-2026-06-20T193807.png
security:
- kind: domain-security
  name: Shield AI Domain Security
  slug: shield-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Shield AI Vulnerability Disclosure
  slug: shield-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: shield-ai
tags:
- Defense
- Autonomy
- Hivemind
- EdgeOS
- Robotics
- Unmanned Systems
- Mission Software
- Edge AI
- V-BAT
- ITAR
- Swarming
website: https://shield.ai/
---
