---
access_model:
  confidence: low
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
- group: commercial
  href: https://artifacts.apis.io/orchid/plans/orchid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orchid-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://orchid.exchange/ehr-security
- group: auth
  href: https://artifacts.apis.io/orchid/security/orchid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orchid-trust-center.yml
- group: design
  href: https://artifacts.apis.io/orchid/conformance/orchid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orchid-conformance.yml
- group: other
  href: https://artifacts.apis.io/orchid/hosts/orchid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orchid-hosts.yml
- group: build
  href: https://artifacts.apis.io/orchid/integrations/orchid-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orchid-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/orchid/security/orchid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orchid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orchid.health
- group: commercial
  title: ''
  type: Pricing
  url: https://orchid.exchange/pricing
- group: company
  title: ''
  type: Blog
  url: https://orchid.exchange/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orchid.exchange/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orchid.exchange/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hey-orchid
coverage:
  checked: '2026-12-23'
  detail: Orchid Exchange Inc. sells a clinician-facing therapy practice platform (EHR, scheduling, billing, telehealth) on orchid.health and orchid.exchange; the rendered site, pricing, security, FAQ, privacy and terms pages name no API, developer docs or integration program, and api.orchid.health does not resolve.
  evidence:
  - status: 200
    url: https://orchid.health
  - status: 200
    url: https://orchid.exchange/pricing
  - status: 200
    url: https://orchid.exchange/ehr-security
  - status: 200
    url: https://orchid.exchange/privacy-policy
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Orchid provides an all-in-one therapy platform for mental health professionals and practitioners. It offers tools for payment processing, patient referral programs, group practice capabilities, automated superbill, integrated EHR, scheduling, HIPAA compliance, provider websites, and personalized marketing to help private practices grow and manage administrative tasks. Operated by Orchid Exchange Inc. (Wilmington, DE), it also runs the orchid.exchange client-facing directory where people book individual therapy sessions and support groups with vetted, licensed providers. Orchid does not publish a public developer API.
image: https://orchid.exchange/orchid-logo-meta-tag.png
layout: provider
modified: '2026-12-23'
name: Orchid
nav: Providers
network: true
overview: 'Orchid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Therapy Platform, Mental Health, Scheduling, Payment Processing, and HIPAA Compliance.


  Orchid''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Orchid Plans Pricing
  plan_count: 4
  slug: orchid-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Orchid Rate Limits
  slug: orchid-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 20.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orchid Domain Security
  slug: orchid-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: Orchid Trust Center
  slug: orchid-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: orchid
tags:
- Therapy Platform
- Mental Health
- Scheduling
- Payment Processing
- HIPAA Compliance
- Provider Marketing
- Referral Programs
- Healthcare
- Electronic Health Records
website: https://orchid.health
---
