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
  href: https://artifacts.apis.io/sophys/hosts/sophys-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sophys-hosts.yml
- group: other
  href: https://artifacts.apis.io/sophys/vendors/sophys-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sophys-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sophys/security/sophys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sophys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sophyshealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sophyshealth.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Sophys Health's site (www.sophyshealth.com) is a single marketing page for custom wellness AI agents with a contact form and a privacy policy; it links no docs, API reference, SDK or spec, /docs, /llms.txt and /sitemap.xml return 404, and api./docs.sophyshealth.com do not answer.
  evidence:
  - status: 200
    url: https://www.sophyshealth.com/
  - status: 404
    url: https://www.sophyshealth.com/docs
  - status: 404
    url: https://www.sophyshealth.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sophys builds purpose‑built multimodal AI agents for wellness platforms, mental‑health applications, and coaching services. The agents provide empathetic, 24/7 emotional support, crisis intervention, habit‑tracking and personalized coaching, and can be integrated via flexible APIs across mobile, web, wearables and voice channels.
image: https://www.sophyshealth.com/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: Sophys
nav: Providers
network: true
overview: Sophys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Wellness Platforms, Mental Health Apps, Coaching Services, and Behavioral Analytics.
random_paper: 38
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sophys Domain Security
  slug: sophys-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sophys
tags:
- AI Agents
- Wellness Platforms
- Mental Health Apps
- Coaching Services
- Behavioral Analytics
- Voice Integration
- Crisis Support
website: https://www.sophyshealth.com/
---
