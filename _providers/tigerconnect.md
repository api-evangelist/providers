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
  href: https://artifacts.apis.io/tigerconnect/security/tigerconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tigerconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tigerconnect.com
- group: company
  title: ''
  type: Blog
  url: https://tigerconnect.com/resources/blog-articles/
- group: operate
  title: ''
  type: Support
  url: https://tigerconnect.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tigerconnect.com/legal/terms-of-service-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tigerconnect.com/privacy-notice/
- group: operate
  href: https://artifacts.apis.io/tigerconnect/changelog/tigerconnect-changelog.yml
  title: TigerConnect Release Notes
  type: ChangeLog
  url: changelog/tigerconnect-changelog.yml
- group: design
  href: https://artifacts.apis.io/tigerconnect/lifecycle/tigerconnect-lifecycle.yml
  title: TigerConnect Lifecycle & SLA
  type: Lifecycle
  url: lifecycle/tigerconnect-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tigerconnect/llms/tigerconnect-llms.txt
  title: TigerConnect llms.txt
  type: LLMsTxt
  url: llms/tigerconnect-llms.txt
- group: auth
  href: https://artifacts.apis.io/tigerconnect/security/tigerconnect-domain-security.yml
  title: TigerConnect Domain Security
  type: DomainSecurity
  url: security/tigerconnect-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tigerconnect/privacy/tigerconnect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tigerconnect-privacy-policy.yml
created: '2026-07-17'
description: TigerConnect is a healthcare clinical communication and collaboration (CC&C) platform used by 7,000+ healthcare organizations to unify secure messaging, clinical collaboration, alarm management, physician and nurse scheduling, patient engagement, nurse call, and pre-hospital care-team coordination on one activation layer. It integrates with 200+ medical devices and EHR systems and adds an AI orchestration engine (CareConduit) that routes alerts and workflows to the right clinical role at the right time. TigerConnect is recognized as a leader in the 2025 Gartner Magic Quadrant for Clinical Communications and Collaboration. The company publishes end-user product release notes, an SLA, and legal terms, but exposes no public developer API portal or OpenAPI at this time.
image: https://tigerconnect.com/wp-content/uploads/2024/05/TigerConnect-white-logo.jpg
layout: provider
modified: '2026-07-21'
name: Tigerconnect
nav: Providers
network: true
overview: 'Tigerconnect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Communication, Collaboration, and Secure Messaging.


  Tigerconnect''s developer surface includes engineering blog, support, changelog, and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tigerconnect/tigerconnect-2026-09-02T163735.png
security:
- kind: domain-security
  name: Tigerconnect Domain Security
  slug: tigerconnect-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tigerconnect
tags:
- Company
- Healthcare
- Clinical Communication
- Collaboration
- Secure Messaging
- Care Coordination
- Patient Engagement
- Alarm Management
- Scheduling
- Nurse Call
- EHR Integration
website: https://tigerconnect.com
---
