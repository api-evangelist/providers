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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://portal.xploro.health/trust
- group: other
  href: https://artifacts.apis.io/xploro/hosts/xploro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xploro-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.xploro.health/
- group: auth
  href: https://artifacts.apis.io/xploro/security/xploro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xploro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xploro/security/xploro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xploro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xploro.health/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xploro-health
created: '2026-12-25'
description: Xploro (Xploro Inc., also styled Xploro Ltd) is a digital health company that delivers interactive health education to children and young patients facing hospital treatment, using gamification, augmented reality and AI-driven, personalised experiences to explain medical procedures and reduce anxiety. The platform pairs a patient app with a parent web app and a clinician management portal. Co-founded by CEO Dom Raban and headquartered in Cleveland, Ohio; privately held and listed on Nasdaq Private Market. No public developer API or documentation is published; its website currently shows a holding page.
image: https://media.licdn.com/dms/image/v2/C4D0BAQGy1IDexNvXUQ/company-logo_200_200/company-logo_200_200/0/1630545904154/xploro_ltd_logo?e=2147483647&v=beta&t=Q6v1-JsGbCT6zE2vdSIr2Hb3vLxTsYna0GJRXmgMzok
layout: provider
modified: '2026-12-25'
name: Xploro
nav: Providers
network: true
overview: Xploro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, Pediatrics, and Patient Education.
plans:
- name: Xploro Plans Pricing
  plan_count: 0
  slug: xploro-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Xploro Rate Limits
  slug: xploro-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 12.1
      score: 6.1
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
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
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xploro Domain Security
  slug: xploro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Xploro Trust Center
  slug: xploro-trust-center
  summary_line: HIPAA, GDPR
slug: xploro
tags:
- Company
- Digital Health
- Healthcare
- Pediatrics
- Patient Education
- Gamification
- Augmented Reality
- Artificial Intelligence
website: https://xploro.health/
---
