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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/augmentus/plans/augmentus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/augmentus-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://wp-legacy.augmentus.tech/feed/
- group: company
  title: ''
  type: Website
  url: https://www.augmentus.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://guide.augmentus.tech/docs
- group: operate
  title: ''
  type: Support
  url: https://augmentus.atlassian.net/servicedesk/customer/portal/2
- group: company
  title: ''
  type: Blog
  url: https://www.augmentus.tech/category/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.augmentus.tech/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://account.augmentus.tech/register
- group: start
  title: ''
  type: Login
  url: https://account.augmentus.tech/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.augmentus.tech/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.augmentus.tech/legal/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.augmentus.tech/release-notes
- group: operate
  href: https://artifacts.apis.io/augmentus/changelog/augmentus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/augmentus-changelog.yml
- group: agent
  href: https://artifacts.apis.io/augmentus/llms/augmentus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/augmentus-llms.txt
- group: auth
  href: https://artifacts.apis.io/augmentus/security/augmentus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augmentus-domain-security.yml
created: '2026-07-17'
description: Augmentus is a no-code adaptive robotics company (founded 2019, offices in Singapore and Pflugerville, Texas) that turns industrial robots into AI-driven automation systems programmable without code or a teach pendant. Its platform pairs 3D scanning and computer vision with AI motion planning to auto-generate robot toolpaths for welding, surface finishing, spraying, sandblasting, sanding, and material removal across ABB, FANUC, KUKA, Yaskawa, Kawasaki, Universal Robots, and Techman arms — cutting process automation from weeks to minutes. Sold as Standard (CAD-based toolpaths) and Pro (vision-guided) tiers. Surfaced as a portfolio company of sierra-ventures; profiled here from public sources. Augmentus ships a desktop/on-prem product rather than a public web API, so this profile is identity-and-presence oriented.
image: https://www.augmentus.tech/wp-content/uploads/2024/12/Augmentus-logo-x2.webp
layout: provider
modified: '2026-10-06'
name: Augmentus
nav: Providers
network: true
overview: 'Augmentus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Industrial Automation, No-Code, and Manufacturing.


  Augmentus'' developer surface includes documentation, support, engineering blog, pricing, signup flow, changelog, and 9 more developer resources.'
plans:
- name: Augmentus Plans Pricing
  plan_count: 3
  slug: augmentus-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augmentus/augmentus-2026-07-25T201712.png
security:
- kind: domain-security
  name: Augmentus Domain Security
  slug: augmentus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: augmentus
tags:
- Company
- Robotics
- Industrial Automation
- No-Code
- Manufacturing
- Robot Programming
- Computer Vision
- Artificial Intelligence
website: https://www.augmentus.tech/
---
