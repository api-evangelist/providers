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
- group: auth
  href: https://artifacts.apis.io/arca/security/arca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arca-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://arcawealth.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/arca/security/arca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arca-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arca/well-known/arca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arca-well-known.yml
- group: auth
  href: https://artifacts.apis.io/arca/well-known/arca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arca-security.txt
- group: agent
  href: https://artifacts.apis.io/arca/llms/arca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arca-llms.txt
- group: company
  title: ''
  type: Website
  url: https://arcawealth.ai
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/arca
created: '2026-07-17'
description: 'Arca (Arca Financial, Inc.) is an AI-native wealth management company founded by former Plaid product leader Rron Rexha and headquartered in New York. It pairs human financial advisors with a fully integrated, agentic platform in which AI agents are the primary operational users: monitoring emails, calls, documents, market data, and news, coordinating with one another, generating dynamic user interfaces, and executing multi-step advisory workflows so advisors can focus on client relationships. Arca is an SEC-registered investment adviser managing over $1 billion in client assets, and raised $64M across a seed round (led by Venrock) and a Series A (led by General Catalyst, with Index Ventures and Venrock). It has no public developer API surface at this time; this profile captures its public identity and security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arca.png
layout: provider
modified: '2026-07-18'
name: Arca
nav: Providers
network: true
overview: Arca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fintech, Financial Services, and Wealth Management.
random_paper: 7
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arca/arca-2026-07-25T201009.png
security:
- kind: domain-security
  name: Arca Domain Security
  slug: arca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arca Vulnerability Disclosure
  slug: arca-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arca
tags:
- Company
- Artificial Intelligence
- Fintech
- Financial Services
- Wealth Management
- Wealth Advisory
- AI Agents
- Agentic Platform
website: https://arcawealth.ai
---
