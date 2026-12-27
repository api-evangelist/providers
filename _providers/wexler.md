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
  url: https://wexler.ai
- group: start
  title: ''
  type: Login
  url: https://app.wexler.ai
- group: start
  title: ''
  type: SignUp
  url: https://wexler.ai/request-a-demo
- group: company
  title: ''
  type: Blog
  url: https://wexler.ai/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wexler.ai/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/wexler/security/wexler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wexler-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wexler/security/wexler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wexler-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wexler/security/wexler-trust-center.yml
  title: ''
  type: Compliance
  url: security/wexler-trust-center.yml
- group: other
  href: https://artifacts.apis.io/wexler/privacy/wexler-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wexler-privacy-policy.yml
created: '2026-07-17'
description: Wexler AI operates a Fact Intelligence Platform built for legal disputes and investigations. Its AI system, including an assistant named Kim, extracts, structures, and verifies facts across large document sets with source attribution, surfaces inconsistencies and contradictions in evidence, builds chronological case timelines, and produces confidence-scored, testable facts grounded in source materials. It is used by enterprise and AmLaw100 law firms for early case assessment. Wexler currently exposes no public developer API; this profile captures its public identity and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wexler.png
layout: provider
modified: '2026-07-21'
name: Wexler
nav: Providers
network: true
overview: 'Wexler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and Document Analysis.


  Wexler''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wexler/wexler-2026-09-02T170643.png
security:
- kind: domain-security
  name: Wexler Domain Security
  slug: wexler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wexler Trust Center
  slug: wexler-trust-center
  summary_line: SOC 2, ISO 27001
slug: wexler
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- Document Analysis
- Fact Intelligence
- Litigation
website: https://wexler.ai
---
