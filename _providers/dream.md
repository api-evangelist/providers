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
- group: auth
  href: https://artifacts.apis.io/dream/security/dream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dreamgroup.com/
- group: company
  title: ''
  type: About
  url: https://dreamgroup.com/about
- group: company
  title: ''
  type: Blog
  url: https://dreamgroup.com/research-and-news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreamgroup.com/privacy-notice
- group: company
  title: ''
  type: Careers
  url: https://dreamgroup.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dreamsecurity/
- group: other
  href: https://artifacts.apis.io/dream/privacy/dream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dream-privacy-policy.yml
created: '2026-07-17'
description: 'Dream (Dream Security / Dream Group) is an AI company for national cybersecurity and sovereign AI, founded in 2023 by Shalev Hulio, former Austrian Chancellor Sebastian Kurz, and Gil Dolev, with offices in Tel Aviv, Vienna, and Abu Dhabi. Dream builds a full sovereign AI stack that nations own, control, and operate with zero foreign reliance, delivered on-premises and air-gapped with no foreign telemetry. Its platform spans three products: Atlas, a national AI platform that turns government data into knowledge and decisions across intelligence, finance, health, and supply chain; Sphere, a unified cyber-defense system protecting government and critical infrastructure against nation-state threats; and Hero, an autonomous multi-agent solution for vulnerability discovery and patching. Backed by Bain Capital Ventures and others at a multibillion-dollar valuation, Dream has no public developer API surface; this profile captures its identity and domain-security posture.'
image: https://cdn.prod.website-files.com/6a1324866930e66fe78a27d6/6a324f843f505cd83850fcc0_og.jpg
layout: provider
modified: '2026-07-18'
name: Dream
nav: Providers
network: true
overview: 'Dream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Artificial Intelligence, and Sovereign AI.


  Dream''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 13.3
      score: 7.6
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.99
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dream/dream-2026-10-11T185121.png
security:
- kind: domain-security
  name: Dream Domain Security
  slug: dream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dream
tags:
- Company
- Security
- Cybersecurity
- Artificial Intelligence
- Sovereign AI
- National Security
- Critical Infrastructure
- GovTech
website: https://dreamgroup.com/
---
