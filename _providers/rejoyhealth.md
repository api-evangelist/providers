---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: API for Rejoyhealth AI care team platform
  name: Rejoy API
  slug: rejoy-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/rejoyhealth/plans/rejoyhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rejoyhealth-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rejoyhealth/conformance/rejoyhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rejoyhealth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rejoyhealth/llms/rejoyhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rejoyhealth-llms.txt
- group: other
  href: https://artifacts.apis.io/rejoyhealth/hosts/rejoyhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rejoyhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/rejoyhealth/vendors/rejoyhealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rejoyhealth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rejoyhealth.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.rejoyhealth.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rejoyhealth.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rejoyhealth.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.rejoyhealth.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.rejoyhealth.com/blog
- group: auth
  href: https://artifacts.apis.io/rejoyhealth/security/rejoyhealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rejoyhealth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rejoyhealth/security/rejoyhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rejoyhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rejoyhealth.com
coverage:
  checked: '2026-12-24'
  detail: The provider's site serves HTML for /openapi.json with no parsable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.rejoyhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Rejoyhealth provides an AI-powered care team platform for clinics and hospitals, offering tools such as AI Scribe, AI Coder, AI Receptionist, and AI Interpreter to automate documentation, coding, patient communication, and front‑desk operations. The suite is HIPAA‑compliant, integrates clinical decision support, medical search, and multilingual interpretation, aiming to reduce administrative workload and improve care efficiency.
layout: provider
modified: '2026-12-20'
name: Rejoyhealth
nav: Providers
network: true
overview: 'Rejoyhealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI-Healthcare, Clinical Documentation, Medical Coding, Patient Communication, and Clinical Decision Support.


  Rejoyhealth''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Rejoyhealth Plans Pricing
  plan_count: 4
  slug: rejoyhealth-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 22.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rejoyhealth Domain Security
  slug: rejoyhealth-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Rejoyhealth Vulnerability Disclosure
  slug: rejoyhealth-vulnerability-disclosure
  summary_line: no policy recorded
slug: rejoyhealth
tags:
- AI-Healthcare
- Clinical Documentation
- Medical Coding
- Patient Communication
- Clinical Decision Support
- Medical Search
website: https://rejoyhealth.com
---
