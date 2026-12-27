---
access_model:
  confidence: low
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Harvey does not currently publish a public, self-serve developer API. Integrations with document management systems, research tools, and firm workflows are delivered through Harvey's Ecosystem program
  name: Harvey Platform
  slug: harvey-platform
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/harvey-ai/rate-limits/harvey-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harvey-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harvey-ai/finops/harvey-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/harvey-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/harvey-ai/plans/harvey-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harvey-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/harvey-ai/security/harvey-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/harvey-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/harvey-ai/security/harvey-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harvey-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harvey-ai/security/harvey-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harvey-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.harvey.ai
- group: company
  title: ''
  type: Blog
  url: https://www.harvey.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harvey.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harvey.ai/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/harvey__ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/harvey
created: '2026-05-23'
description: Harvey is a domain-specific AI platform built for elite law firms and in-house legal departments. Its product suite includes Assistant (question answering, document analysis, and drafting), Vault (secure document storage and bulk analysis), Knowledge (legal, regulatory, and tax research), Workflow Agents (pre-built and customizable legal agents), Harvey Mobile, and an Ecosystem of integrations with existing legal tools. Harvey is sold via enterprise contracts to large law firms and corporate legal teams, and does not currently publish a self-serve public developer API; integrations are arranged through direct sales and partnership engagements.
finops:
- has_sources: false
  method: generated
  name: Harvey Finops
  primary_unit: ''
  service_category: API
  slug: harvey-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/harvey-ai.png
layout: provider
modified: '2026-05-23'
name: Harvey
nav: Providers
network: true
overview: 'Harvey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Law Firms, Legal Research, and Contract Analysis.


  Harvey''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Harvey Plans Pricing
  plan_count: 0
  slug: harvey-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Harvey Rate Limits
  slug: harvey-ai-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harvey-ai/harvey-ai-2026-06-20T182535.png
security:
- kind: domain-security
  name: Harvey Domain Security
  slug: harvey-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Harvey Vulnerability Disclosure
  slug: harvey-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Harvey Trust Center
  slug: harvey-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: harvey-ai
tags:
- Artificial Intelligence
- Legal Tech
- Law Firms
- Legal Research
- Contract Analysis
- Due Diligence
- Litigation
- Workflow Agents
- Enterprise
- Vault
website: https://www.harvey.ai
---
