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
- group: company
  title: ''
  type: Blog
  url: https://www.tenzai.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.tenzai.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.tenzai.com/
- group: company
  title: ''
  type: Careers
  url: https://www.tenzai.com/careers
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tenzai.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tenzai.com/
- group: auth
  href: https://artifacts.apis.io/tenzai/security/tenzai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenzai-domain-security.yml
created: '2026-07-17'
description: Tenzai is an AI-native cybersecurity company building an autonomous, agentic AI "hacker" for the enterprise. Its AI agents continuously discover, chain, and exploit hard-to-find vulnerabilities across enterprise software and validate them in production the way a human red team would, aiming to bring nation-grade offensive security to every engineering organization. Founded in 2025 by Guardicore founders Pavel Gurvich and Ariel Zeitlin together with Ofri Ziv, Itamar Tal, and Aner Mazur, the Tel Aviv-based company launched out of stealth in November 2025 with a $75M seed round (one of the largest in cybersecurity) led by Greylock Partners, Battery Ventures, and Lux Capital at a reported $330M valuation. Tenzai targets the penetration-testing market with continuous, AI-driven offensive validation. As of this profile the company exposes a marketing site, a research blog, careers, and a SOC 2 Type 1 trust center, but no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenzai.png
layout: provider
modified: '2026-10-06'
name: Tenzai
nav: Providers
network: true
overview: 'Tenzai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Artificial Intelligence, and Penetration Testing.


  Tenzai''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenzai/tenzai-2026-09-02T163114.png
security:
- kind: domain-security
  name: Tenzai Domain Security
  slug: tenzai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tenzai Trust Center
  slug: tenzai-trust-center
  summary_line: SOC 2 Type 1
slug: tenzai
tags:
- Company
- Cybersecurity
- Security
- Artificial Intelligence
- Penetration Testing
- Application Security
- AI Agents
- Offensive Security
website: https://www.tenzai.com/
---
