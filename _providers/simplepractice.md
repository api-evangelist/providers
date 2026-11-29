---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Partner-only integration announced by SimplePractice Enterprise (September 2022) that connects to overlapping SimplePractice provider accounts so that Employee Assistance Programs (EAPs), Managed Care
  name: SimplePractice Enterprise Scheduling API
  provenance: modeled
  slug: simplepractice-enterprise-scheduling-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/simplepractice/security/simplepractice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simplepractice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplepractice/security/simplepractice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplepractice-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplepractice
- group: company
  title: ''
  type: Website
  url: https://www.simplepractice.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplepractice
- group: docs
  title: ''
  type: Documentation
  url: https://www.simplepractice.com/press/simplepractice-enterprise-launches-api/
- group: commercial
  href: https://artifacts.apis.io/simplepractice/plans/simplepractice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplepractice-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/simplepractice/finops/simplepractice-finops.yml
  title: ''
  type: FinOps
  url: finops/simplepractice-finops.yml
created: '2026-07-10'
description: SimplePractice is a cloud-based practice management platform and EHR for behavioral and mental health, therapy, and wellness practices, covering scheduling, client management, telehealth, intake and clinical documentation, insurance and superbill billing, and a secure client portal (Client Secure Messaging). As of this cataloging, SimplePractice does NOT publish a public, self-serve developer API - there is no developer portal, no documented REST endpoints, no OpenAPI, and no webhooks for third parties. The only programmatic surface is the partner-only SimplePractice Enterprise scheduling integration, which lets EAPs and Managed Care Organizations view in-network provider availability and request appointments; it is delivered through customized partnerships rather than as public developer documentation. Third-party pages that advertise a "stable SimplePractice REST API" for clients, appointments, notes, or billing are unofficial and not backed by any SimplePractice developer
  program.
finops:
- has_sources: true
  method: generated
  name: SimplePractice Finops
  primary_unit: ''
  service_category: Practice Management and EHR
  slug: simplepractice-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplepractice.png
layout: provider
modified: '2026-07-25'
name: SimplePractice
nav: Providers
network: true
overview: 'SimplePractice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Behavioral Health, Mental Health, Electronic Health Records, Practice Management, and Healthcare.


  SimplePractice''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: SimplePractice Plans Pricing
  plan_count: 5
  slug: simplepractice-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 10.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simplepractice/simplepractice-2026-09-02T155541.png
security:
- kind: domain-security
  name: SimplePractice Domain Security
  slug: simplepractice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SimplePractice Vulnerability Disclosure
  slug: simplepractice-vulnerability-disclosure
  summary_line: no policy recorded
slug: simplepractice
tags:
- Behavioral Health
- Mental Health
- Electronic Health Records
- Practice Management
- Healthcare
- Scheduling
- Telehealth
- HIPAA
- Partner API
website: https://www.simplepractice.com
---
