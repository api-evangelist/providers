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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gambit/security/gambit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gambit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gambit.security/
- group: company
  title: ''
  type: Blog
  url: https://gambit.security/news-resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gambit.security/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gambit.security/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gambitsecurity/
- group: commercial
  href: https://artifacts.apis.io/gambit/terms/gambit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gambit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gambit/privacy/gambit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gambit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gambit/eligibility/gambit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gambit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gambit/ai-preferences/gambit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gambit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gambit/data-license/gambit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gambit-data-license.yml
created: '2026-07-17'
description: Gambit Security is an Israeli cyber-resilience company, founded in 2024 by Unit 8200 veterans Alon Gromakov (CEO), Sa'ar Elias (CPO) and May Kogan (CTO), that emerged from stealth in February 2026 with $61M in seed and Series A funding from Cyberstarts, Kleiner Perkins and Spark Capital. Its product, Balens, is an AI-native autonomous resilience platform that continuously maps every resource in an environment into end-to-end business applications, revealing dependencies, backup coverage and immutability, detecting infrastructure drift, scoring Cyber Resilience Posture Management (CRPM) and validating real-world recovery paths against ransomware and outages. It also automates compliance evidence for frameworks such as DORA, NIST CSF and SOX. Gambit does not currently publish a public developer API, OpenAPI, or developer portal.
image: https://cdn.prod.website-files.com/69944dd945f20ca4a27a7c47/699abf4a5a9155ff8e4ffb89_pink%20mark.avif
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gambit.security over HTTP.
  name: Gambit MCP Server
  slug: gambit
modified: '2026-07-19'
name: Gambit
nav: Providers
network: true
overview: 'Gambit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cybersecurity, Cyber Resilience, and Ransomware.


  Gambit''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.8
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/gambit/gambit-2026-07-25T215410.png
security:
- kind: domain-security
  name: Gambit Domain Security
  slug: gambit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gambit
tags:
- Company
- Artificial Intelligence
- Cybersecurity
- Cyber Resilience
- Ransomware
- Backup and Recovery
- Cloud Security
- Compliance
- DORA
- Israel
website: https://gambit.security/
---
