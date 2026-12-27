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
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing access to verified EU law content for AI assistants.
  name: AcquisLaw API
  slug: acquislaw-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/acquislaw-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/acquislaw-com/well-known/acquislaw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acquislaw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/acquislaw-com/hosts/acquislaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acquislaw-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/acquislaw-com/security/acquislaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acquislaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acquislaw.com/
- group: docs
  title: ''
  type: Documentation
  url: https://acquislaw.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acquislaw.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acquislaw.com/terms
- group: commercial
  href: https://artifacts.apis.io/acquislaw-com/terms/acquislaw-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acquislaw-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acquislaw-com/privacy/acquislaw-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acquislaw-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acquislaw-com/eligibility/acquislaw-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acquislaw-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acquislaw-com/ai-preferences/acquislaw-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acquislaw-com-ai-preferences.yml
coverage:
  checked: '2026-10-31'
  detail: Documentation exists but provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://acquislaw.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Acquis provides verified EU law content inside AI assistants, offering real-time answers to legal questions with citations to official EU regulations. The platform supports the AI Act, Cyber Resilience Act, GDPR and other regulations, delivering verbatim provisions, cryptographic verification, and plain‑language explanations. Users can trial the service for free, then choose Basic or Pro plans for ongoing access.
image: https://acquislaw.com/opengraph-image.png?e3a2047ceba065c0
layout: provider
modified: '2026-10-31'
name: Acquis
nav: Providers
network: true
overview: 'Acquis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, EU Law, and Software-as-a-Service.


  Acquis'' developer surface includes documentation and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acquislaw-com/acquislaw-com-2026-12-08T090921.png
security:
- kind: domain-security
  name: Acquis Domain Security
  slug: acquislaw-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acquislaw-com
tags:
- Company
- Artificial Intelligence
- Legal Tech
- EU Law
- Software-as-a-Service
website: https://acquislaw.com/
---
