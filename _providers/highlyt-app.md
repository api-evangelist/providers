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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation not publicly available; site is a JavaScript shell with no machine‑readable contracts.
  name: Highlyt API
  slug: highlyt-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/highlyt-app/security/highlyt-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/highlyt-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/highlyt-app/llms/highlyt-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highlyt-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/highlyt-app/well-known/highlyt-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/highlyt-app-security.txt
- group: agent
  href: https://artifacts.apis.io/highlyt-app/well-known/highlyt-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/highlyt-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/highlyt-app/hosts/highlyt-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/highlyt-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/highlyt-app/vendors/highlyt-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/highlyt-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://highlyt.app/terms
- group: operate
  title: ''
  type: Support
  url: https://highlyt.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://highlyt.app/privacy
- group: start
  title: ''
  type: Login
  url: https://highlyt.app/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://highlyt.app/for/developers
- group: company
  title: ''
  type: Blog
  url: https://highlyt.app/blog
- group: auth
  href: https://artifacts.apis.io/highlyt-app/security/highlyt-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/highlyt-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/highlyt-app/security/highlyt-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highlyt-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://highlyt.app/
coverage:
  checked: '2026-11-11'
  detail: Homepage returns a JavaScript shell with  ...  
  evidence:
  - status: 200
    url: https://highlyt.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Highlyt is a PDF highlighter that uses semantic colors to create a knowledge graph from user highlights. Built by Mayank Bohra and Rajika Patel, it helps serious readers and researchers turn notes into AI‑readable context, supporting integration via APIs for developers.
image: https://highlyt.app/og-image.png
layout: provider
modified: '2026-11-11'
name: Highlyt
nav: Providers
network: true
overview: 'Highlyt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PDF, Highlighting, Knowledge Graph, and Artificial Intelligence.


  Highlyt''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 18.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highlyt-app/highlyt-app-2026-12-08T214629.png
security:
- kind: domain-security
  name: Highlyt Domain Security
  slug: highlyt-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Highlyt Vulnerability Disclosure
  slug: highlyt-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: highlyt-app
tags:
- Company
- PDF
- Highlighting
- Knowledge Graph
- Artificial Intelligence
- Productivity
website: https://highlyt.app/
---
