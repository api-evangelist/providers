---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: API for Sellular's AI-powered SEO and discoverability tools
  name: Sellular API
  slug: sellular-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sellular-online/plans/sellular-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sellular-online-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://sellular.online/terms
- group: design
  href: https://artifacts.apis.io/sellular-online/conformance/sellular-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sellular-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sellular-online/llms/sellular-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sellular-online-llms.txt
- group: auth
  href: https://artifacts.apis.io/sellular-online/well-known/sellular-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sellular-online-security.txt
- group: agent
  href: https://artifacts.apis.io/sellular-online/well-known/sellular-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sellular-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/sellular-online/hosts/sellular-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sellular-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/sellular-online/vendors/sellular-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sellular-online-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sellular.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sellular.online/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sellular.online/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://sellular.online/docs
- group: auth
  href: https://artifacts.apis.io/sellular-online/security/sellular-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sellular-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sellular-online/security/sellular-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellular-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sellular.online/
coverage:
  checked: '2026-11-24'
  detail: Docs page is a JavaScript-rendered single-page app, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://sellular.online/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Sellular provides AI-powered SEO and discoverability tools for SaaS companies, offering directory listings, automated OG image generation, SEO audits, email outreach templates, and analytics dashboards. The platform helps startups launch smarter by automating submissions to over 30 curated directories, generating AI-tailored profiles, and delivering real-time visibility scores. It includes free tools like robots.txt and llms.txt generators, as well as paid plans with advanced AI credits and featured spotlight placements.
image: https://sellular.online/api/og
layout: provider
modified: '2026-11-24'
name: Sellular
nav: Providers
network: true
overview: 'Sellular is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, SEO, Artificial Intelligence, Marketing, and Directory.


  Sellular''s developer surface includes pricing, documentation, and 13 more developer resources.'
plans:
- name: Sellular Plans Pricing
  plan_count: 3
  slug: sellular-online-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 23.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sellular Domain Security
  slug: sellular-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sellular Vulnerability Disclosure
  slug: sellular-online-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sellular-online
tags:
- Software-as-a-Service
- SEO
- Artificial Intelligence
- Marketing
- Directory
website: https://sellular.online/
---
