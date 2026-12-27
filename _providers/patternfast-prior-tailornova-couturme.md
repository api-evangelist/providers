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
  href: https://artifacts.apis.io/patternfast-prior-tailornova-couturme/plans/patternfast-prior-tailornova-couturme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patternfast-prior-tailornova-couturme-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/patternfast-prior-tailornova-couturme/hosts/patternfast-prior-tailornova-couturme-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/patternfast-prior-tailornova-couturme-hosts.yml
- group: build
  href: https://artifacts.apis.io/patternfast-prior-tailornova-couturme/integrations/patternfast-prior-tailornova-couturme-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/patternfast-prior-tailornova-couturme-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/patternfast-prior-tailornova-couturme/vendors/patternfast-prior-tailornova-couturme-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/patternfast-prior-tailornova-couturme-vendors.yml
- group: auth
  href: https://artifacts.apis.io/patternfast-prior-tailornova-couturme/security/patternfast-prior-tailornova-couturme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patternfast-prior-tailornova-couturme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patternfast.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://patternfast.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://patternfast.com/blog
- group: operate
  title: ''
  type: Support
  url: https://patternfast.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://patternfast.com/faq
- group: start
  title: ''
  type: Login
  url: https://app.patternfast.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.patternfast.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patternfast.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patternfast.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://patternfast.com/enterprise
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://patternfast.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: PatternFast lists "API" and "Integrations" only as features of its Enterprise plan, priced "Contact us" and reached through a contact/POC form, and publishes no API reference, developer docs or machine-readable contract on patternfast.com or app.patternfast.com.
  evidence:
  - status: 200
    url: https://patternfast.com/pricing
  - status: 200
    url: https://patternfast.com/contact?topic=enterprise
  - status: 404
    url: https://patternfast.com/api
  - status: 404
    url: https://patternfast.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: 'PatternFast, Inc. (formerly Tailornova / Couturme; Y Combinator-backed) builds a browser-based, AI-assisted fashion design and production platform: sketch-to-pattern AI that generates flat patterns, pattern making, automatic grading to brand fit charts, marker making, tech packs with BOM and costing, and visualization tools for designers, brands and manufacturers. Patterns export as DXF (AAMA/ASTM) and PLT and documents as PDF and XLSX. An API, integrations, SSO and audit export are offered only on the Enterprise plan through sales; no public API documentation or contract is published.'
image: https://patternfast.com/logo-mark.svg
layout: provider
modified: '2026-12-23'
name: PatternFast
nav: Providers
network: true
overview: 'PatternFast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Apparel, Pattern Making, and Design.


  PatternFast''s developer surface includes pricing, engineering blog, support, FAQ, signup flow, and 11 more developer resources.'
plans:
- name: PatternFast Plans Pricing
  plan_count: 7
  slug: patternfast-prior-tailornova-couturme-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PatternFast Domain Security
  slug: patternfast-prior-tailornova-couturme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: patternfast-prior-tailornova-couturme
tags:
- Company
- Fashion
- Apparel
- Pattern Making
- Design
- Artificial Intelligence
- Manufacturing
- Software-as-a-Service
website: https://patternfast.com/
---
