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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/psychhub/plans/psychhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/psychhub-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://psychhub.com/security
- group: agent
  href: https://artifacts.apis.io/psychhub/llms/psychhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/psychhub-llms.txt
- group: other
  href: https://artifacts.apis.io/psychhub/hosts/psychhub-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/psychhub-hosts.yml
- group: other
  href: https://artifacts.apis.io/psychhub/vendors/psychhub-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/psychhub-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://psychhub.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://psychhub.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://psychhub.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://psychhub.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://psychhub.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://lms.psychhub.com/login
- group: auth
  href: https://artifacts.apis.io/psychhub/security/psychhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/psychhub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/psychhub/security/psychhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/psychhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/psychhub/security/psychhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/psychhub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://psychhub.com
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI or other machine‑readable contract found on psychhub.com (404 on /openapi.json and related paths).
  evidence:
  - status: 404
    url: https://psychhub.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Psychhub provides a clinical skill development platform for behavioral health professionals. It offers accredited courses, AI‑driven skill practice simulators, and certification pathways. Co‑founded by therapist Marjorie Morrison and former Congressman Patrick J. Kennedy, Psychhub partners with payers, providers, and professional associations to build a national quality standard for mental‑health care.
image: https://psychhub.com/og-default.webp
layout: provider
modified: '2026-12-20'
name: Psychhub
nav: Providers
network: true
overview: 'Psychhub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Training, Behavioral Health, AI Therapy Simulator, Provider Organizations, and Health Payers.


  Psychhub''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Psychhub Plans Pricing
  plan_count: 3
  slug: psychhub-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 21.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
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
  name: Psychhub Domain Security
  slug: psychhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Psychhub Vulnerability Disclosure
  slug: psychhub-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Psychhub Trust Center
  slug: psychhub-trust-center
  summary_line: SOC 2, HIPAA
slug: psychhub
tags:
- Clinical Training
- Behavioral Health
- AI Therapy Simulator
- Provider Organizations
- Health Payers
- Mental Health Allies
- Government Associations
website: https://psychhub.com
---
