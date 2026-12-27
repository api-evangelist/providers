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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/skience-the-athene-group/security/skience-the-athene-group-trust-center.yml
  title: ''
  type: Compliance
  url: security/skience-the-athene-group-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/skience-the-athene-group/security/skience-the-athene-group-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/skience-the-athene-group-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/skience-the-athene-group/security/skience-the-athene-group-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/skience-the-athene-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skience-the-athene-group/security/skience-the-athene-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skience-the-athene-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skience-the-athene-group/security/skience-the-athene-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skience-the-athene-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skience.com/
created: '2026-07-17'
description: Skience, a product of The Athene Group, is a wealth management technology company that delivers a Salesforce-based platform for firms undergoing digital transformation. Its platform serves broker-dealers, registered investment advisors (RIAs), and enterprise wealth management organizations with digital client and advisor onboarding, automated account opening, data management and aggregation, and advisor productivity tooling built natively on the Salesforce Financial Services Cloud ecosystem. Skience is backed by Insight Partners and operates as a private SaaS provider; it does not publish a public developer API, OpenAPI specification, or developer portal, but it does maintain a SafeBase-hosted trust center documenting SOC 2 Type 2 and SOC 2 + HITRUST attestations and a responsible disclosure program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skience-the-athene-group.png
layout: provider
modified: '2026-07-21'
name: Skience (The Athene Group)
nav: Providers
network: true
overview: Skience (The Athene Group) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Financial Services, WealthTech, and Salesforce.
random_paper: 20
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 8.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 4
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
    operational_transparency: 9.5
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skience-the-athene-group/skience-the-athene-group-2026-09-02T155725.png
security:
- kind: domain-security
  name: Skience (The Athene Group) Domain Security
  slug: skience-the-athene-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skience (The Athene Group) Vulnerability Disclosure
  slug: skience-the-athene-group-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Skience (The Athene Group) Trust Center
  slug: skience-the-athene-group-trust-center
  summary_line: SOC 2 Type 2, SOC 2 + HITRUST
slug: skience-the-athene-group
tags:
- Company
- Wealth Management
- Financial Services
- WealthTech
- Salesforce
- Onboarding
- Account Opening
- Data Management
- Software-as-a-Service
website: https://www.skience.com/
---
