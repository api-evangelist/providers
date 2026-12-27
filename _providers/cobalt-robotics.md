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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Cobalt Robotics platform providing security monitoring and robot control.
  name: Cobalt Robotics API
  slug: cobalt-robotics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cobalt-robotics/llms/cobalt-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cobalt-robotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/cobalt-robotics/well-known/cobalt-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cobalt-robotics-well-known.yml
- group: other
  href: https://artifacts.apis.io/cobalt-robotics/hosts/cobalt-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cobalt-robotics-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cobaltai.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://www.cobaltai.com/register-for-free-2025-isc-west/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cobaltai.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.cobaltai.com/leadership/
- group: auth
  href: https://artifacts.apis.io/cobalt-robotics/security/cobalt-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobalt-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cobaltai.com/
- group: commercial
  href: https://artifacts.apis.io/cobalt-robotics/terms/cobalt-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cobalt-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cobalt-robotics/privacy/cobalt-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cobalt-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cobalt-robotics/eligibility/cobalt-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cobalt-robotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cobalt-robotics/ai-preferences/cobalt-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cobalt-robotics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cobalt-robotics/data-license/cobalt-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cobalt-robotics-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.cobaltai.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-09'
description: Cobalt Robotics provides AI‑powered physical security monitoring and autonomous security robots. Their platform integrates video, access control, and edge devices, using AI handlers to detect, reason, and act on events such as tailgating, gun detection, and alarm management, delivering autonomous patrols and 24/7 monitoring for enterprises.
image: https://www.cobaltai.com/wp-content/uploads/2024/01/5.-Specialist-at-CCC-scaled.jpg
layout: provider
modified: '2026-10-09'
name: Cobalt Robotics
nav: Providers
network: true
overview: 'Cobalt Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Robotics, Physical Security, and Enterprise.


  Cobalt Robotics'' developer surface includes signup flow and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cobalt-robotics/cobalt-robotics-2026-11-03T124701.png
security:
- kind: domain-security
  name: Cobalt Robotics Domain Security
  slug: cobalt-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cobalt-robotics
tags:
- Security
- Artificial Intelligence
- Robotics
- Physical Security
- Enterprise
website: https://www.cobaltai.com/
---
