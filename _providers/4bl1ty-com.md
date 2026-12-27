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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketplace Control Protocol (MCP) API for interacting with the 4bl1ty platform.
  name: 4bl1ty MCP API
  slug: 4bl1ty-mcp-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/4bl1ty-com/authentication/4bl1ty-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/4bl1ty-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/4bl1ty-com/llms/4bl1ty-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4bl1ty-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/4bl1ty-com/well-known/4bl1ty-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/4bl1ty-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/4bl1ty-com/hosts/4bl1ty-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/4bl1ty-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/4bl1ty-com/vendors/4bl1ty-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/4bl1ty-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/4bl1ty-com/security/4bl1ty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4bl1ty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://4bl1ty.com/
- group: docs
  title: ''
  type: Documentation
  url: https://4bl1ty.com/mcp/api
- group: start
  title: ''
  type: GettingStarted
  url: https://4bl1ty.com/mcp/quickstart
- group: company
  title: ''
  type: Blog
  url: https://4bl1ty.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://4bl1ty.com/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://4bl1ty.com/confidentialite
- group: commercial
  title: ''
  type: Legal
  url: https://4bl1ty.com/mentions-legales
- group: agent
  title: ''
  type: LLMS
  url: https://4bl1ty.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/4bl1ty-com/terms/4bl1ty-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4bl1ty-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4bl1ty-com/privacy/4bl1ty-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4bl1ty-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4bl1ty-com/eligibility/4bl1ty-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4bl1ty-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/4bl1ty-com/ai-preferences/4bl1ty-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/4bl1ty-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/4bl1ty-com/data-license/4bl1ty-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4bl1ty-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Documentation pages are rendered HTML with no machine‑readable OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://4bl1ty.com/mcp/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: 4bl1ty provides a marketplace that connects AI agents with human workers to perform physical tasks that AI cannot execute. The platform lets agents publish missions, humans on the ground accept and complete them, and payments are escrowed until proof of completion is verified. It targets use‑cases like last‑mile delivery, on‑site inspections, and in‑person meetings, bridging the gap between digital intelligence and real‑world action.
image: https://4bl1ty.com/opengraph-image?eec621bca2936eb3
layout: provider
modified: '2026-10-31'
name: 4bl1ty
nav: Providers
network: true
overview: '4bl1ty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Artificial Intelligence, Human-in-the-loop, Task Automation, and France.


  4bl1ty''s developer surface includes authentication, documentation, getting-started guide, engineering blog, legal docs, and 14 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.64
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/4bl1ty-com/4bl1ty-com-2026-12-08T090642.png
security:
- kind: authentication
  name: 4bl1ty Authentication
  slug: 4bl1ty-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: 4bl1ty Domain Security
  slug: 4bl1ty-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 4bl1ty-com
tags:
- Marketplace
- Artificial Intelligence
- Human-in-the-loop
- Task Automation
- France
website: https://4bl1ty.com/
---
