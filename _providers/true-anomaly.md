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
  type: Website
  url: https://www.trueanomaly.space/
- group: company
  title: ''
  type: Blog
  url: https://www.trueanomaly.space/news-content
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trueanomaly.space/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trueanomaly.space/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/true-anomaly/well-known/true-anomaly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/true-anomaly-well-known.yml
- group: auth
  href: https://artifacts.apis.io/true-anomaly/well-known/true-anomaly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/true-anomaly-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.trueanomaly.space/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/true-anomaly/security/true-anomaly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/true-anomaly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/true-anomaly/security/true-anomaly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/true-anomaly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/true-anomaly/llms/true-anomaly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/true-anomaly-llms.txt
- group: commercial
  href: https://artifacts.apis.io/true-anomaly/terms/true-anomaly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/true-anomaly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/true-anomaly/privacy/true-anomaly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/true-anomaly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/true-anomaly/eligibility/true-anomaly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/true-anomaly-eligibility.yml
created: '2026-07-17'
description: True Anomaly is a defense-technology company building spacecraft, software, and payloads for space superiority. Its products include Jackal, a multirole space-superiority platform positioned as a tactical fighter-interceptor for contested orbital environments, and Mosaic, an autonomy software platform that transforms commander intent into autonomous action. The company serves U.S. government and allied defense customers from facilities in Centennial and Colorado Springs, Colorado; Long Beach, California; and Washington, DC. True Anomaly publishes no public API, developer portal, or SDK; its only machine-readable public surface is an RFC 9116 security.txt vulnerability-disclosure contact.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/true-anomaly.png
layout: provider
modified: '2026-07-21'
name: True Anomaly
nav: Providers
network: true
overview: 'True Anomaly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Defense, Aerospace, and Autonomy.


  True Anomaly''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/true-anomaly/true-anomaly-2026-09-02T164325.png
security:
- kind: domain-security
  name: True Anomaly Domain Security
  slug: true-anomaly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: True Anomaly Vulnerability Disclosure
  slug: true-anomaly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: true-anomaly
tags:
- Company
- Space
- Defense
- Aerospace
- Autonomy
- Software
- National Security
- Spacecraft
website: https://www.trueanomaly.space/
---
