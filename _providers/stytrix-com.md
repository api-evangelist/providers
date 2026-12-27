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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: StyTrix provides AI image generation and related services. Documentation is available at the Documentation page.
  name: StyTrix API
  slug: stytrix-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/stytrix-com/plans/stytrix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stytrix-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/stytrix-com/security/stytrix-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stytrix-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/stytrix-com/conformance/stytrix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stytrix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stytrix-com/llms/stytrix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stytrix-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/stytrix-com/well-known/stytrix-com-stytrix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stytrix-com-stytrix-security.txt
- group: auth
  href: https://artifacts.apis.io/stytrix-com/well-known/stytrix-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stytrix-com-security.txt
- group: agent
  href: https://artifacts.apis.io/stytrix-com/well-known/stytrix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stytrix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stytrix-com/hosts/stytrix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stytrix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stytrix-com/vendors/stytrix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stytrix-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stytrix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stytrix.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stytrix.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.stytrix.com/press
- group: start
  title: ''
  type: Login
  url: https://www.stytrix.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.stytrix.com/documentation
- group: company
  title: ''
  type: Blog
  url: https://www.stytrix.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stytrix.com/documentation/quickstart
- group: auth
  href: https://artifacts.apis.io/stytrix-com/security/stytrix-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stytrix-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stytrix-com/security/stytrix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stytrix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stytrix.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are served as JavaScript-rendered single-page apps, preventing machine-readable contract discovery.
  evidence:
  - status: 307
    url: https://www.stytrix.com/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: StyTrix offers an AI‑powered design platform that lets fashion teams generate, edit, and collaborate on sketches, rendered garments, and style iterations in real time. The service provides a shared infinite canvas where multiple users can work together, export designs in PNG, JPG, SVG, or PDF, and access tools through monthly or enterprise subscription plans. It is targeted at fashion professionals, studios, and brands seeking to streamline proposal cycles and reduce sample production costs.
image: https://www.stytrix.com/en/opengraph-image?27b6438c9a70fceb
layout: provider
modified: '2026-11-25'
name: StyTrix
nav: Providers
network: true
overview: 'StyTrix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Fashion Design, Collaborative Canvas, Fashion Tools, and Real-Time Collaboration.


  StyTrix''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: StyTrix Plans Pricing
  plan_count: 5
  slug: stytrix-com-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 27.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 29.7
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StyTrix Domain Security
  slug: stytrix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StyTrix Vulnerability Disclosure
  slug: stytrix-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stytrix-com
tags:
- AI Fashion Design
- Collaborative Canvas
- Fashion Tools
- Real-Time Collaboration
website: https://stytrix.com/
---
