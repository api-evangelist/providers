---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public design tools API providing fonts, icons, colors, palettes, code, SVG and dev utilities. No authentication required for most endpoints, 60 requests per minute per IP.
  name: Jinero API
  slug: api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/jinero-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jinero-online/conformance/jinero-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jinero-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jinero-online/llms/jinero-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jinero-online-llms.txt
- group: other
  href: https://artifacts.apis.io/jinero-online/hosts/jinero-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jinero-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/jinero-online/vendors/jinero-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jinero-online-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jinero.online/terms
- group: auth
  title: ''
  type: Security
  url: https://jinero.online/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jinero.online/privacy
- group: start
  title: ''
  type: Login
  url: https://jinero.online/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jinero-online
- group: operate
  title: ''
  type: ChangeLog
  url: https://jinero.online/changelog
- group: company
  title: ''
  type: Blog
  url: https://jinero.online/blog
- group: docs
  title: ''
  type: APIReference
  url: https://jinero.online/dev/api/reference
- group: auth
  href: https://artifacts.apis.io/jinero-online/authentication/jinero-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jinero-online-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jinero-online/security/jinero-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jinero-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jinero-online/security/jinero-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jinero-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jinero.online/
created: '2026-11-12'
description: Jinero provides a suite of free design tools and a website-to-Figma workflow platform. It offers font libraries, converters, recognizers, icon packs, image editing utilities, color palette generators, and AI‑enhanced image enhancements. The service targets designers and developers looking for quick, web‑based assets and visual transformations without installing software.
image: https://jinero.online/images/og-default.png
layout: provider
modified: '2026-11-12'
name: Jinero
nav: Providers
network: true
overview: 'Jinero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design Tools, Free, Web, Figma, and Image Processing.


  Jinero''s developer surface includes changelog, engineering blog, API reference, authentication, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 22.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.93
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jinero-online/jinero-online-2026-12-08T221815.png
security:
- kind: authentication
  name: Jinero Authentication
  slug: jinero-online-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Jinero Domain Security
  slug: jinero-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jinero Vulnerability Disclosure
  slug: jinero-online-vulnerability-disclosure
  summary_line: no policy recorded
slug: jinero-online
tags:
- Design Tools
- Free
- Web
- Figma
- Image Processing
website: https://jinero.online/
---
