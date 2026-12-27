---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.federato.ai/
- group: commercial
  href: https://artifacts.apis.io/federato/plans/federato-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/federato-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.federato.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.federato.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.federato.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Federato
- group: auth
  href: https://artifacts.apis.io/federato/security/federato-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/federato-trust-center.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.federato.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.federato.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/federato/security/federato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/federato-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/federato/llms/federato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/federato-llms.txt
- group: commercial
  href: https://artifacts.apis.io/federato/terms/federato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/federato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/federato/privacy/federato-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/federato-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/federato/eligibility/federato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/federato-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/federato/data-license/federato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/federato-data-license.yml
created: '2026-07-17'
description: Federato is an AI-native insurance technology platform built for the full policy lifecycle, from submission through policyholder management. Its RiskOps-style tooling spans underwriting workflow, automated submission triage, portfolio and appetite alignment, rate/price/quote, a configurable forms engine, federated data infrastructure, and producer, partner, and policyholder portals. Federato serves insurance carriers, managing general agents (MGAs), MGA aggregators, and mutual insurers. The company is backed by Emergence Capital and announced a $100M Series D led by Goldman Sachs. No public API or open developer reference was found during enrichment; the developer documentation portal (Archbee) is magic-link protected, and the GitHub organization holds only forks of third-party infrastructure tools.
image: https://cdn.prod.website-files.com/68d409d44c688815ba593b39/68dfcfb135ffd60a739bd52f_fe20463d564712d36fff2e7f77e70685_Frame%202147210080.jpg
layout: provider
modified: '2026-07-19'
name: Federato
nav: Providers
network: true
overview: 'Federato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance Tech, Insurtech, Insurance, and Underwriting.


  Federato''s developer surface includes pricing, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Federato Plans Pricing
  plan_count: 0
  slug: federato-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 16.6
      score: 12.0
      weight: 0.15
    base: 17.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/federato/federato-2026-07-25T214318.png
security:
- kind: domain-security
  name: Federato Domain Security
  slug: federato-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Federato Trust Center
  slug: federato-trust-center
  summary_line: trust center published
slug: federato
tags:
- Company
- Insurance Tech
- Insurtech
- Insurance
- Underwriting
- Risk Ops
- Policy Lifecycle
- Artificial Intelligence
website: https://www.federato.ai
---
