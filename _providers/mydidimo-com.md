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
api_count: 1
apis:
- description: API for Popul8 Express providing character generation and asset fitting operations.
  name: Popul8 Express API
  slug: popul8-express-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/mydidimo-com/hosts/mydidimo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mydidimo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mydidimo-com/vendors/mydidimo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mydidimo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mydidimo-com/security/mydidimo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydidimo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydidimo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.didimo.co/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.didimo.co:443/blog-posts/real-time-character-customization-has-arrived-popul8-character-editor-comes-to-unity-and-unreal
- group: company
  title: ''
  type: Blog
  url: https://www.didimo.co:443/blog-posts/real-time-character-customization-has-arrived-popul8-character-editor-comes-to-unity-and-unreal
- group: other
  href: https://artifacts.apis.io/mydidimo-com/privacy/mydidimo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mydidimo-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: API documentation requires booking a demo and requesting a license, no public spec is available.
  evidence:
  - status: 200
    url: https://developer.didimo.co/docs/installing-popul8-express.md
  reason: sales-gate
  state: gated
created: '2026-10-29'
description: Didimo provides a cutting‑edge 3D character creation platform that generates lifelike digital humans, avatars, and crowds at scale. Their technology automates the entire pipeline from single high‑fidelity characters to massive crowds, serving game developers, virtual world creators, and interactive experience designers. The platform supports real‑time customization, integrates with Unity and Unreal, and offers APIs for asset generation, animation, and rendering, enabling rapid development of immersive digital experiences.
image: https://cdn.prod.website-files.com/67a35b48eb6d080a7c18b768/67a6b0b835b20e311e92cef1_Didimo2%23D0EAF0PurpleGradient.svg
layout: provider
modified: '2026-10-29'
name: Didimo
nav: Providers
network: true
overview: 'Didimo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D, Avatars, Artificial Intelligence, Gaming, and Digital Humans.


  Didimo''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mydidimo-com/mydidimo-com-2026-11-03T135932.png
security:
- kind: domain-security
  name: Didimo Domain Security
  slug: mydidimo-com-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: mydidimo-com
tags:
- 3D
- Avatars
- Artificial Intelligence
- Gaming
- Digital Humans
website: https://mydidimo.com/
---
