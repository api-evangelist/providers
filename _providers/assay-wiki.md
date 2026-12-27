---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Assay Wiki platform, providing access to integrations and data.
  name: Assay Wiki API
  slug: assay-wiki-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/assay-wiki/plans/assay-wiki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assay-wiki-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/assay-wiki/changelog/assay-wiki-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/assay-wiki-changelog.yml
- group: agent
  href: https://artifacts.apis.io/assay-wiki/llms/assay-wiki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assay-wiki-llms.txt
- group: agent
  href: https://artifacts.apis.io/assay-wiki/well-known/assay-wiki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assay-wiki-well-known.yml
- group: other
  href: https://artifacts.apis.io/assay-wiki/hosts/assay-wiki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assay-wiki-hosts.yml
- group: other
  href: https://artifacts.apis.io/assay-wiki/vendors/assay-wiki-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assay-wiki-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assay.wiki/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://assay.wiki/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assay.wiki/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://assay.wiki/press/
- group: start
  title: ''
  type: Login
  url: https://app.assay.wiki/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://assay.wiki/changelog/
- group: auth
  href: https://artifacts.apis.io/assay-wiki/security/assay-wiki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assay-wiki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assay.wiki/
- group: company
  title: ''
  type: Blog
  url: https://assay.wiki/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://assay.wiki/pricing/
- group: commercial
  href: https://artifacts.apis.io/assay-wiki/terms/assay-wiki-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assay-wiki-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assay-wiki/privacy/assay-wiki-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assay-wiki-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/assay-wiki/data-license/assay-wiki-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assay-wiki-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: OpenAPI spec URLs redirect to sign‑in page, requiring authentication.
  evidence:
  - status: 307
    url: https://app.assay.wiki/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-01'
description: Assay finds what''s gone out of date across your site, blog, and decks, and has the fix ready for your approval. Nothing publishes, sends, or spends on its own. The platform offers AI SEO & GEO, AI Product Marketer, pricing, resources, changelog, security, integrations, and a free truth graph.
image: https://assay.wiki/assay-v4-social-preview.png
layout: provider
modified: '2026-11-01'
name: Assay
nav: Providers
network: true
overview: 'Assay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content Management, Marketing, Automation, and SEO.


  Assay''s developer surface includes changelog, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Assay Plans Pricing
  plan_count: 1
  slug: assay-wiki-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Assay Rate Limits
  slug: assay-wiki-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.55
  coverage:
    artifact_dirs: 27
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    conformance: unknown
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
screenshot: https://apis.io/screenshots/assay-wiki/assay-wiki-2026-12-08T193034.png
security:
- kind: authentication
  name: Assay Authentication
  slug: assay-wiki-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Assay Domain Security
  slug: assay-wiki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: assay-wiki
tags:
- Artificial Intelligence
- Content Management
- Marketing
- Automation
- SEO
website: https://assay.wiki/
---
