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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://app.honehealth.com/security-policy
- group: start
  title: ''
  type: Login
  url: https://app.honehealth.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.honehealth.com/
- group: auth
  href: https://artifacts.apis.io/hone-health/well-known/hone-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hone-health-security.txt
- group: agent
  href: https://artifacts.apis.io/hone-health/well-known/hone-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hone-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/hone-health/hosts/hone-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hone-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/hone-health/vendors/hone-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hone-health-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honehealth
- group: auth
  href: https://artifacts.apis.io/hone-health/security/hone-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hone-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hone-health/security/hone-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hone-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honehealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.honehealth.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://start.honehealth.com/metis/landing
- group: operate
  title: ''
  type: Support
  url: https://help.honehealth.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honehealth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honehealth.com/privacy/
coverage:
  checked: '2026-12-04'
  detail: Developer portal at https://app.honehealth.com/ returns HTML but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://app.honehealth.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Hone Health provides a digital health platform that connects patients, providers, and payers to streamline care coordination, data sharing, and health management. The company offers tools for appointment scheduling, telehealth visits, medical record integration, and analytics to improve outcomes. Their services aim to enhance patient engagement, reduce administrative burden, and support evidence‑based decision making across the healthcare ecosystem.
image: https://honehealth.com/wp-content/uploads/2026/11/hone-og-image.webp
layout: provider
modified: '2026-12-03'
name: Hone Health
nav: Providers
network: true
overview: 'Hone Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telehealth, Longevity, Men''s Health, Women''s Health, and Personalized Medicine.


  Hone Health''s developer surface includes documentation, getting-started guide, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 12.1
      score: 20.3
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 20.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hone-health/hone-health-2026-12-08T214930.png
security:
- kind: domain-security
  name: Hone Health Domain Security
  slug: hone-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hone Health Vulnerability Disclosure
  slug: hone-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hone-health
tags:
- Telehealth
- Longevity
- Men's Health
- Women's Health
- Personalized Medicine
- Concierge Care
website: https://honehealth.com/
---
