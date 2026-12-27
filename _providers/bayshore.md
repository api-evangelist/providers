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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bayshore/security/bayshore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayshore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bayshore.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bayshore.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bayshore-ai/
- group: other
  href: https://artifacts.apis.io/bayshore/privacy/bayshore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bayshore-privacy-policy.yml
created: '2026-07-17'
description: Bayshore (bayshore AI GmbH) is a Munich-based legal and compliance technology company building an agentic AI platform that turns any ruleset — from sector regulations to internal corporate policies — into deterministic, machine-readable guardrails for AI agents. Positioned as a "Legal & Compliance Front Door," the platform handles incoming requests from business teams, auto-clears low-risk cases with instant responses, escalates complex matters to human reviewers, and maintains audit-ready documentation for every decision. Founded in 2024 by Paul F. Welter, Philipp Wiegand, and Erik Krauter, the company focuses on highly regulated industries including finance (MaRisk, DORA, NIS2), pharma, defense (export controls, sanctions), and cross-industry programs (GDPR, anti-bribery, antitrust, third-party due diligence). Bayshore raised an $8M seed round led by Earlybird Venture Capital in 2026. This profile currently exposes no public API, developer portal, or specifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bayshore.png
layout: provider
modified: '2026-07-18'
name: Bayshore
nav: Providers
network: true
overview: Bayshore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Compliance, RegTech, and Artificial Intelligence.
random_paper: 21
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bayshore/bayshore-2026-07-25T202453.png
security:
- kind: domain-security
  name: Bayshore Domain Security
  slug: bayshore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bayshore
tags:
- Company
- Legal Tech
- Compliance
- RegTech
- Artificial Intelligence
- AI Agents
- Governance
website: https://www.bayshore.ai/
---
