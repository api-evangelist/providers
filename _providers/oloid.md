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
- description: Passwordless authentication API for OLOID platform.
  name: OLOID API
  slug: oloid-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/oloid/conformance/oloid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oloid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oloid/llms/oloid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oloid-llms.txt
- group: other
  href: https://artifacts.apis.io/oloid/hosts/oloid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oloid-hosts.yml
- group: other
  href: https://artifacts.apis.io/oloid/vendors/oloid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oloid-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://oloid.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oloid.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.oloid.com/resources/guides
- group: company
  title: ''
  type: Blog
  url: https://www.oloid.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/oloid/security/oloid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oloid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oloid.com
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.oloid.com/resources/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: OLOID is a passwordless authentication platform that secures shared device access for frontline workers. It leverages facial recognition, RFID badges, NFC, QR codes, and other biometric methods to provide secure, seamless login experiences on shared devices. Founded in 2019 and backed by investors such as Dell Technologies Capital and Okta Ventures, OLOID serves enterprises seeking to protect frontline staff with AI-driven identity assurance. The platform offers AI agents, multi-factor authentication, and integration capabilities for enterprise security workflows.
layout: provider
modified: '2026-12-17'
name: OLOID
nav: Providers
network: true
overview: 'OLOID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Authentication, Identity, Biometric, Frontline Workers, and Artificial Intelligence.


  OLOID''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 17.9
      score: 9.5
      weight: 0.15
    base: 14.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OLOID Domain Security
  slug: oloid-domain-security
  summary_line: TLSv1.3 · HSTS
slug: oloid
tags:
- Authentication
- Identity
- Biometric
- Frontline Workers
- Artificial Intelligence
website: https://www.oloid.com
---
