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
- group: agent
  href: https://artifacts.apis.io/trainbeyond/llms/trainbeyond-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trainbeyond-llms.txt
- group: other
  href: https://artifacts.apis.io/trainbeyond/hosts/trainbeyond-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trainbeyond-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trainbeyond.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trainbeyond.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.trainbeyond.com/blog/
- group: auth
  href: https://artifacts.apis.io/trainbeyond/security/trainbeyond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainbeyond-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trainbeyond.com/
- group: commercial
  href: https://artifacts.apis.io/trainbeyond/terms/trainbeyond-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trainbeyond-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trainbeyond/privacy/trainbeyond-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trainbeyond-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trainbeyond/eligibility/trainbeyond-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trainbeyond-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trainbeyond/ai-preferences/trainbeyond-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trainbeyond-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trainbeyond/data-license/trainbeyond-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trainbeyond-data-license.yml
coverage:
  checked: '2026-10-21'
  detail: No OpenAPI or other machine-readable contract found on known hosts.
  evidence:
  - status: 308
    url: https://trainbeyond.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: Strivve, operating under the brand TrainBeyond, provides industrial virtual reality training and safety simulation platforms for sectors such as oil & gas, chemicals, manufacturing, construction, and logistics. Their immersive VR solutions enable hands‑on practice of hazardous tasks, equipment operation, and emergency response without real‑world risk, improving workforce safety and skill retention. The company offers multi‑platform delivery (headset, desktop, mobile) and integrates with learning management systems via LTI 1.3.
image: https://www.trainbeyond.com/media/hero-rig.jpg
layout: provider
modified: '2026-10-21'
name: Strivve
nav: Providers
network: true
overview: 'Strivve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Training, Safety, and Industrial.


  Strivve''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trainbeyond/trainbeyond-2026-11-03T145011.png
security:
- kind: domain-security
  name: Strivve Domain Security
  slug: trainbeyond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trainbeyond
tags:
- Company
- Virtual Reality
- Training
- Safety
- Industrial
website: https://trainbeyond.com/
---
