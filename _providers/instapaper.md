---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 19.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Instapaper API v2 provides endpoints to manage bookmarks, folders, tags, highlights, and account information.
  name: Instapaper API
  slug: instapaper-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/instapaper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/instapaper/authentication/instapaper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instapaper-authentication.yml
- group: design
  href: https://artifacts.apis.io/instapaper/errors/instapaper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instapaper-problem-types.yml
- group: other
  href: https://artifacts.apis.io/instapaper/hosts/instapaper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instapaper-hosts.yml
- group: other
  href: https://artifacts.apis.io/instapaper/vendors/instapaper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instapaper-vendors.yml
- group: build
  href: https://artifacts.apis.io/instapaper/packages/instapaper-packages.yml
  title: ''
  type: SDKs
  url: packages/instapaper-packages.yml
- group: build
  href: https://artifacts.apis.io/instapaper/packages/instapaper-packages.yml
  title: ''
  type: Packages
  url: packages/instapaper-packages.yml
- group: auth
  href: https://artifacts.apis.io/instapaper/security/instapaper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instapaper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instapaper.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.instapaper.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.instapaper.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.instapaper.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.instapaper.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.instapaper.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.instapaper.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instapaper.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instapaper.com/about-legal/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instapaper.com/about-legal/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instapaper
- group: commercial
  href: https://artifacts.apis.io/instapaper/terms/instapaper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instapaper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instapaper/privacy/instapaper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instapaper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instapaper/eligibility/instapaper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instapaper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/instapaper/ai-preferences/instapaper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/instapaper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/instapaper/data-license/instapaper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instapaper-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/instapaper/instaparser-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/instapaper/instapaper-claude-plugin
coverage:
  checked: '2026-10-28'
  detail: Developers page documents API v2 endpoints but no OpenAPI/Swagger spec is published.
  evidence:
  - status: 200
    url: https://instapaper.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Instapaper is a read‑it‑later service that lets users save web articles to read later across devices such as iOS, Android, desktop browsers, and e‑readers. Founded in 2008, it offers a clean, distraction‑free reading experience, supports offline access, highlights, notes, and integrates with services like Pocket, Flipboard, and Twitter. The service provides a simple HTTP API for developers to add, retrieve, and manage saved items, documented at https://www.instapaper.com/api/1.
image: https://www.instapaper.com/static/img/instapaper-logo.png
layout: provider
modified: '2026-10-28'
name: Instapaper
nav: Providers
network: true
overview: 'Instapaper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Read-it-Later, Productivity, Web Service, and Bookmarking.


  Instapaper''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.81
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instapaper/instapaper-2026-11-03T133845.png
security:
- kind: authentication
  name: Instapaper Authentication
  slug: instapaper-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Instapaper Domain Security
  slug: instapaper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instapaper
tags:
- Company
- Read-it-Later
- Productivity
- Web Service
- Bookmarking
website: https://instapaper.com/
---
