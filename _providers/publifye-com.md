---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publifye provides various subdomain APIs but no public machine-readable contract was found.
  name: Publifye API
  slug: publifye-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/publifye-com/mcp/publifye-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/publifye-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/publifye-com/llms/publifye-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publifye-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/publifye-com/well-known/publifye-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publifye-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/publifye-com/hosts/publifye-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publifye-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://publifye.com/news
- group: auth
  href: https://artifacts.apis.io/publifye-com/security/publifye-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publifye-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publifye.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.publifye.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Publifye
- group: operate
  title: ''
  type: Support
  url: https://publifye.com/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publifye.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publifye.com/privacy.html
- group: commercial
  href: https://artifacts.apis.io/publifye-com/terms/publifye-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/publifye-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/publifye-com/privacy/publifye-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/publifye-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/publifye-com/eligibility/publifye-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/publifye-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/publifye-com/ai-preferences/publifye-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/publifye-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/publifye-com/data-license/publifye-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/publifye-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No public API documentation or machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://publifye.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Publifye AS is a Norwegian Bible publishing company based in Oslo, offering over 4,200 Bible editions and a suite of AI‑enhanced tools for Scripture study, publishing, document management, and Norwegian data integration. Their platform provides APIs that enable developers to access biblical texts, leverage AI for content generation, and integrate publishing workflows into applications. Publifye focuses on combining traditional publishing expertise with modern AI capabilities to serve churches, scholars, and developers worldwide.
image: https://publifye.com/og-image.png
layout: provider
modified: '2026-10-29'
name: publifye-com
nav: Providers
network: true
overview: 'publifye-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bible, Publishing, Artificial Intelligence, and Norway.


  publifye-com''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: publifye-com Plans Pricing
  plan_count: 0
  slug: publifye-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: publifye-com Rate Limits
  slug: publifye-com-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.47
  coverage:
    artifact_dirs: 27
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
    developer_ergonomics: 7.0
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/publifye-com/publifye-com-2026-11-03T141709.png
security:
- kind: authentication
  name: publifye-com Authentication
  slug: publifye-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: publifye-com Domain Security
  slug: publifye-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: publifye-com
tags:
- Company
- Bible
- Publishing
- Artificial Intelligence
- Norway
- Data
website: https://publifye.com/
---
