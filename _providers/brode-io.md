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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/brode-io/plans/brode-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brode-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/brode-io/llms/brode-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brode-io-llms.txt
- group: other
  href: https://artifacts.apis.io/brode-io/hosts/brode-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brode-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brode.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brode.io/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://brode.io/en/pricing
- group: start
  title: ''
  type: Login
  url: https://brode.io/en/login
- group: company
  title: ''
  type: Blog
  url: https://brode.io/en/blog
- group: auth
  href: https://artifacts.apis.io/brode-io/security/brode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brode-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brode.io/
- group: commercial
  href: https://artifacts.apis.io/brode-io/terms/brode-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brode-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brode-io/privacy/brode-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brode-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brode-io/eligibility/brode-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brode-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brode-io/data-license/brode-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brode-io-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://brode.io/api/mcp
  - status: 200
    url: https://brode.io/
  reason: partner-login
  state: gated
created: '2026-11-03'
description: Brode provides professional-quality vectorization and machine embroidery services, converting images (PNG, JPG, SVG, WebP, GIF, BMP, TIFF) into studio-quality vector files (SVG, PDF, EPS, DXF) and ready-to-stitch embroidery files (DST, PES, JEF, VP3, EXP, U01, XXX). Free plan available, no credit card required.
image: https://brode.io/opengraph-image
layout: provider
modified: '2026-11-03'
name: Brode
nav: Providers
network: true
overview: 'Brode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vectorization, Machine Embroidery, Design Tools, Fabrication, and CAD.


  Brode''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Brode Plans Pricing
  plan_count: 4
  slug: brode-io-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brode Domain Security
  slug: brode-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brode-io
tags:
- Vectorization
- Machine Embroidery
- Design Tools
- Fabrication
- CAD
- Branding
- Laser Cutting
- File Conversion
website: https://brode.io/
---
