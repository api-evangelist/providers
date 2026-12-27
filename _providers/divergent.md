---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/divergent/security/divergent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divergent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.divergent.us/
- group: operate
  title: ''
  type: Support
  url: https://www.divergent.us/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.divergent.us/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.divergent.us/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/divergent3d
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/divergent-stock
- group: agent
  href: https://artifacts.apis.io/divergent/llms/divergent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/divergent-llms.txt
- group: commercial
  href: https://artifacts.apis.io/divergent/plans/divergent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/divergent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/divergent/rate-limits/divergent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/divergent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/divergent/terms/divergent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/divergent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/divergent/privacy/divergent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/divergent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/divergent/eligibility/divergent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/divergent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/divergent/ai-preferences/divergent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/divergent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/divergent/data-license/divergent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/divergent-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Divergent sells manufactured metal structures and DAPS production capacity under negotiated contracts — its whole public web presence is a five-URL marketing site whose own robots.txt disallows /api, with api., developer., docs. and portal. subdomains all NXDOMAIN and every /.well-known/ and OpenAPI path returning 404.
  evidence:
  - status: 404
    url: https://www.divergent.us/openapi.json
  - status: 404
    url: https://www.divergent.us/.well-known/agent-card.json
  - status: 200
    url: https://www.divergent.us/sitemap.xml
  - status: 404
    url: https://www.divergent.us/docs
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Divergent Technologies, Inc. is a Torrance and Long Beach, California manufacturer that built the Divergent Adaptive Production System (DAPS), an end-to-end software-hardware production system for industrial digital manufacturing. DAPS pairs AI-driven generative design software with in-house metal additive manufacturing — the Monolith One printer, compatible with aluminum, nickel, steel and titanium alloys — and automated fixtureless robotic assembly, so complex multi-part structures can be engineered, printed and assembled without fixed tooling. Founded in 2013 by Kevin and Lukas Czinger, the company is a Tier 1 supplier to global automotive OEMs and has expanded into aerospace and defense, including selection under the US Air Force Eglin Wide Agile Acquisition Contract. Divergent sells manufactured structures and production capacity, not software: it publishes no developer portal, no public API, and no machine-readable contract of any kind.'
image: https://ihglvckx7z2732pf.public.blob.vercel-storage.com/daps_desaturated.png
layout: provider
modified: '2026-08-12'
name: Divergent
nav: Providers
network: true
overview: 'Divergent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, 3D Printing, Industrial, and Aerospace.


  Divergent''s developer surface includes support and 14 more developer resources.'
plans:
- name: Divergent Plans Pricing
  plan_count: 0
  slug: divergent-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Divergent Rate Limits
  slug: divergent-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/divergent/divergent-2026-09-02T145245.png
security:
- kind: domain-security
  name: Divergent Domain Security
  slug: divergent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: divergent
tags:
- Company
- Manufacturing
- 3D Printing
- Industrial
- Aerospace
- Defense
- Automotive
- Robotics
- Generative Design
website: https://www.divergent.us/
---
