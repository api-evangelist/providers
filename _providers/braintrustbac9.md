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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Braintrust platform
  name: Braintrust API
  slug: braintrust-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/braintrustbac9/llms/braintrustbac9-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braintrustbac9-llms.txt
- group: agent
  href: https://artifacts.apis.io/braintrustbac9/well-known/braintrustbac9-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braintrustbac9-well-known.yml
- group: other
  href: https://artifacts.apis.io/braintrustbac9/hosts/braintrustbac9-hosts.yml
  title: ''
  type: Hosts
  url: hosts/braintrustbac9-hosts.yml
- group: other
  href: https://artifacts.apis.io/braintrustbac9/vendors/braintrustbac9-vendors.yml
  title: ''
  type: Vendors
  url: vendors/braintrustbac9-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.usebraintrust.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usebraintrust.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.usebraintrust.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usebraintrust.com/
- group: auth
  href: https://artifacts.apis.io/braintrustbac9/security/braintrustbac9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braintrustbac9-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usebraintrust.com
- group: company
  title: ''
  type: Blog
  url: https://www.usebraintrust.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usebraintrust.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usebraintrust.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.usebraintrust.com/about
- group: commercial
  href: https://artifacts.apis.io/braintrustbac9/terms/braintrustbac9-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/braintrustbac9-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/braintrustbac9/privacy/braintrustbac9-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/braintrustbac9-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/braintrustbac9/eligibility/braintrustbac9-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/braintrustbac9-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/braintrustbac9/data-license/braintrustbac9-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/braintrustbac9-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/braintrustbac9
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Braintrust is an AI infrastructure company offering a talent marketplace, AI interview software (AIR), and workflow automation (Nexus). It connects enterprises with 2M+ vetted professionals, provides AI‑powered recruiting, and builds AI tools for enterprise work. Founded in 2018, Braintrust delivers transparent pricing and compliance solutions for modern talent acquisition.
image: https://www.usebraintrust.com/og-image.png
layout: provider
modified: '2026-10-03'
name: Braintrustbac9
nav: Providers
network: true
overview: 'Braintrustbac9 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Talent Marketplace, AI Recruiting, Enterprise Hiring, Workflow Automation, and Human Data Infrastructure.


  Braintrustbac9''s developer surface includes support, pricing, documentation, engineering blog, and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/braintrustbac9/braintrustbac9-2026-11-03T122445.png
security:
- kind: domain-security
  name: Braintrustbac9 Domain Security
  slug: braintrustbac9-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: braintrustbac9
tags:
- Talent Marketplace
- AI Recruiting
- Enterprise Hiring
- Workflow Automation
- Human Data Infrastructure
website: https://www.usebraintrust.com
---
