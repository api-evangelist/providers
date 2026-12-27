---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CMS-mandated (CMS-9115-F) FHIR Patient Access API through which Zing Health Medicare Advantage members can share their plan data with third-party apps. Zing Health's own website does not link or docum
  name: Zing Health Patient Access API
  slug: zing-health-patient-access-api
artifact_total: 6
common:
- group: start
  href: https://artifacts.apis.io/zing-health/sandbox/zing-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zing-health-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/zing-health/authentication/zing-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zing-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zing-health/scopes/zing-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zing-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/zing-health/conformance/zing-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zing-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/zing-health/a2a/zing-health-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zing-health-a2a.yml
- group: other
  href: https://artifacts.apis.io/zing-health/hosts/zing-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zing-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/zing-health/integrations/zing-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zing-health-integration-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myzinghealth.com/plans
- group: other
  title: ''
  type: Leadership
  url: https://www.myzinghealth.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://blog.myzinghealth.com/
- group: auth
  href: https://artifacts.apis.io/zing-health/security/zing-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zing-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myzinghealth.com/
- group: company
  title: ''
  type: About
  url: https://www.myzinghealth.com/about-us
- group: start
  title: ''
  type: Login
  url: https://www.myzinghealth.com/member
- group: company
  title: ''
  type: Careers
  url: https://www.myzinghealth.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myzinghealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myzinghealth.com/uploads/option/Terms_of_Use.pdf
created: '2026-12-01'
description: Zing Health is a Chicago-based Medicare Advantage health plan founded in 2019 by physician entrepreneurs Eric E. Whitaker, MD, MPH, and Kenneth Alleyne, MD, with co-founders Health2047 and Garfield Collins. It offers community-based, tech-enabled Medicare Advantage plans (HMO, HMO-POS and C-SNP) aimed at chronically underserved populations, with member, broker, provider and pharmacy portals on myzinghealth.com. No public developer API or API documentation is published on its website.
image: https://www.myzinghealth.com/assets/zing_images/header/zing_health_logo.png
layout: provider
modified: '2026-12-01'
name: Zing Health
nav: Providers
network: true
overview: 'Zing Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, Medicare Advantage, and Health Plans.


  Zing Health''s developer surface includes sandbox, authentication, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Zing Health Plans Pricing
  plan_count: 0
  slug: zing-health-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Zing Health Rate Limits
  slug: zing-health-rate-limits
scopes:
- name: Zing Health Scopes
  scope_count: 6
  slug: zing-health-scopes
  summary_line: 6 scopes
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.51
      facet: regulatory
      mean: 16.6
      score: 26.7
      weight: 0.15
    base: 21.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zing Health Authentication
  slug: zing-health-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zing Health Domain Security
  slug: zing-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: zing-health
tags:
- Company
- Healthcare
- Health Insurance
- Medicare Advantage
- Health Plans
- Insurance
website: https://www.myzinghealth.com/
---
