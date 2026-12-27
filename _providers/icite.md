---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: true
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/icite/plans/icite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icite-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/icite/llms/icite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icite-llms.txt
- group: agent
  href: https://artifacts.apis.io/icite/well-known/icite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/icite-well-known.yml
- group: other
  href: https://artifacts.apis.io/icite/hosts/icite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icite-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/icite
- group: auth
  href: https://artifacts.apis.io/icite/security/icite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icite.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.icite.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icite.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.icite.io/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/icite/terms/icite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/icite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/icite/privacy/icite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/icite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/icite/eligibility/icite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/icite-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/icite/data-license/icite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/icite-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No public API documentation or machine-readable contract was found for Icite.
  evidence:
  - status: 404
    url: https://api.icite.io/
  - status: 200
    url: https://app.icite.io/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Icite provides an Identity Intelligence Platform for Security Operations, enabling correlation of identity, access, and activity across all connected systems. It helps detect threats that traditional EDR, cloud, and SIEM solutions miss, offering comprehensive ITDR capabilities for enterprises seeking unified security visibility and response.
image: https://framerusercontent.com/images/Vcd2rUSkEM6DUcfByGvfaN1vYXk.png
layout: provider
modified: '2026-10-29'
name: Icite
nav: Providers
network: true
overview: 'Icite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Identity, ITDR, Platform, and Software-as-a-Service.


  Icite''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Icite Plans Pricing
  plan_count: 2
  slug: icite-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icite/icite-2026-11-03T133611.png
security:
- kind: domain-security
  name: Icite Domain Security
  slug: icite-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: icite
tags:
- Security
- Identity
- ITDR
- Platform
- Software-as-a-Service
- Company
website: https://icite.io/
---
