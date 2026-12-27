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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference and pricing information for Malama Health services.
  name: Malama Health API
  slug: malama-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/malama-health/hosts/malama-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/malama-health-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heymalama.co/terms
- group: auth
  title: ''
  type: Security
  url: https://heymalama.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heymalama.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://heymalama.co/plans
- group: company
  title: ''
  type: Newsroom
  url: https://heymalama.co/press
- group: company
  title: ''
  type: Blog
  url: https://heymalama.co/blog
- group: auth
  href: https://artifacts.apis.io/malama-health/security/malama-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malama-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heymalama.co
coverage:
  checked: '2026-12-23'
  detail: Provider's website lists API pricing but no machine-readable specification is available.
  evidence:
  - status: 200
    url: https://heymalama.co/plans
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Malama Health provides a digital platform that supports Medicaid-eligible pregnant and postpartum individuals with comprehensive care coordination, health education, and social support services. The platform integrates with healthcare providers and state Medicaid systems to streamline enrollment, track health outcomes, and connect users to resources such as nutrition counseling, mental health services, and community assistance. By leveraging data analytics and personalized outreach, Malama Health aims to improve maternal health outcomes and reduce disparities among underserved populations.
layout: provider
modified: '2026-12-21'
name: Malama Health
nav: Providers
network: true
overview: 'Malama Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Medicaid, Pregnancy Support, Postpartum Care, Care Management, and Social Determinants.


  Malama Health''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Malama Health Domain Security
  slug: malama-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: malama-health
tags:
- Medicaid
- Pregnancy Support
- Postpartum Care
- Care Management
- Social Determinants
- Health Integration
website: https://www.heymalama.co
---
