---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
- description: API for Kika meeting‑notes platform
  name: Kika API
  slug: kika-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/getkika-app/plans/getkika-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getkika-app-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getkika.app/security
- group: agent
  href: https://artifacts.apis.io/getkika-app/well-known/getkika-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getkika-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getkika-app/hosts/getkika-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getkika-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getkika.app/terms
- group: auth
  title: ''
  type: Security
  url: https://getkika.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getkika.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getkika.app/mcp/pricing
- group: company
  title: ''
  type: Blog
  url: https://getkika.app/blog
- group: auth
  href: https://artifacts.apis.io/getkika-app/security/getkika-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getkika-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getkika-app/security/getkika-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getkika-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getkika-app/security/getkika-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getkika-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getkika.app/
created: '2026-11-09'
description: Kika is a meeting‑notes platform that captures, organizes and reminds you of every promise made during calls. It supports 90+ languages, offers AI‑powered summaries, and integrates with calendars and CRM tools to ensure you never miss a follow‑up. The service provides a web app and native clients for macOS, Windows and mobile, focusing on productivity and collaboration for teams and individuals.
image: https://getkika.app/og.png
layout: provider
modified: '2026-11-09'
name: Kika
nav: Providers
network: true
overview: 'Kika is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Note Taking, Follow Up, and Security.


  Kika''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Kika Plans Pricing
  plan_count: 1
  slug: getkika-app-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getkika-app/getkika-app-2026-12-08T212107.png
security:
- kind: domain-security
  name: Kika Domain Security
  slug: getkika-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kika Vulnerability Disclosure
  slug: getkika-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Kika Trust Center
  slug: getkika-app-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: getkika-app
tags:
- Note Taking
- Follow Up
- Security
website: https://getkika.app/
---
