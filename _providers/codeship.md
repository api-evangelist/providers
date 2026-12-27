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
- description: Codeship is a Continuous Integration Platform in the cloud
  name: Codeship
  slug: codeship
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cloudbees.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cloudbees.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/codeship/security/codeship-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/codeship-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/codeship/security/codeship-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codeship-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codeship/security/codeship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeship-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.cloudbees.com/docs/cloudbees-codeship/latest/api-overview/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Codeship is a Continuous Integration Platform in the cloud
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codeship.png
layout: provider
modified: '2026-10-06'
name: Codeship
nav: Providers
network: true
overview: 'Codeship is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Continuous Integration, Developer Tools, and Public APIs.


  Codeship''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codeship/codeship-2026-06-20T174706.png
security:
- kind: domain-security
  name: Codeship Domain Security
  slug: codeship-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Codeship Vulnerability Disclosure
  slug: codeship-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Codeship Trust Center
  slug: codeship-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: codeship
tags:
- Continuous Integration
- Developer Tools
- Public APIs
website: https://docs.cloudbees.com/docs/cloudbees-codeship/latest/api-overview/
---
