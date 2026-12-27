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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://theator.io/newsroom
- group: company
  title: ''
  type: Website
  url: https://theator.io/
- group: company
  title: ''
  type: About
  url: https://theator.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theator.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theator.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://theator.io/contact
- group: auth
  href: https://artifacts.apis.io/theator/security/theator-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/theator-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.theator.io/
- group: auth
  title: ''
  type: Security
  url: https://theator.io/security/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/theator/security/theator-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theator-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theator/security/theator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theator-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/theator/well-known/theator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theator-well-known.yml
- group: agent
  href: https://artifacts.apis.io/theator/llms/theator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theator-llms.txt
created: '2026-07-17'
description: 'Theator is a surgical intelligence platform that turns minimally invasive surgical video into structured, actionable intelligence. The company processes operative video footage into procedural insights, outcomes data, and surgery-to-text documentation for three audiences: surgeons seeking objective performance feedback, hospital and health-system executives tracking outcomes and efficiency, and revenue-cycle teams improving documentation and coding. Theator is a healthcare technology company backed by Insight Partners and partners with AWS and Oracle Health. It maintains a formal security and compliance posture (SOC 2, ISO 27001, HIPAA, GDPR) published via its trust center. No public first-party developer API, SDK, or documentation surface has been identified; this profile captures the company''s public web, trust, and security surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/theator.png
layout: provider
modified: '2026-10-06'
name: Theator
nav: Providers
network: true
overview: 'Theator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Surgery, Surgical Intelligence, and Medical Video.


  Theator''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theator/theator-2026-09-02T163421.png
security:
- kind: domain-security
  name: Theator Domain Security
  slug: theator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Theator Vulnerability Disclosure
  slug: theator-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Theator Trust Center
  slug: theator-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: theator
tags:
- Company
- Healthcare
- Surgery
- Surgical Intelligence
- Medical Video
- Artificial Intelligence
- Clinical Analytics
- Health Tech
website: https://theator.io/
---
