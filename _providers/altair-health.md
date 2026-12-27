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
  url: https://trust.altair-health.com/
- group: agent
  href: https://artifacts.apis.io/altair-health/llms/altair-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altair-health-llms.txt
- group: other
  href: https://artifacts.apis.io/altair-health/hosts/altair-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altair-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/altair-health/integrations/altair-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/altair-health-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/altair-health/security/altair-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/altair-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/altair-health/security/altair-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altair-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altair-health.com/
- group: company
  title: ''
  type: About
  url: https://altair-health.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://altair-health.com/docs
- group: company
  title: ''
  type: Blog
  url: https://altair-health.com/docs/blog
- group: company
  title: ''
  type: Newsroom
  url: https://altair-health.com/news
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://trust.altair-health.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altair-health.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altair-health.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/s7-lab
- group: other
  title: ''
  type: Email
  url: mailto:hello@altair-health.com
created: '2026-12-09'
description: 'Altair (altair-health.com), operated by S7 Lab, Inc. and backed by Y Combinator, is an AI medical billing service that runs a practice''s revenue cycle end to end: eligibility checks, prior authorization, claim submission, denials and appeals, patient billing and collections, and cash posting. It publishes a documentation and reference library on billing, payers, denials and specialties, a billing news feed, and a trust center; no public developer API is advertised on its site.'
image: https://altair-health.com/og-image.png
layout: provider
modified: '2026-12-09'
name: Altair
nav: Providers
network: true
overview: 'Altair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Billing, Revenue Cycle Management, and Artificial Intelligence.


  Altair''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Altair Plans Pricing
  plan_count: 0
  slug: altair-health-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Altair Rate Limits
  slug: altair-health-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 12.1
      score: 12.3
      weight: 0.15
    base: 13.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Altair Domain Security
  slug: altair-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Altair Trust Center
  slug: altair-health-trust-center
  summary_line: HIPAA
slug: altair-health
tags:
- Company
- Healthcare
- Medical Billing
- Revenue Cycle Management
- Artificial Intelligence
- Insurance Claims
- Prior Authorization
website: https://altair-health.com/
---
