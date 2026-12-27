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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/pocket-gems/security/pocket-gems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocket-gems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pocketgems.com/
- group: company
  title: ''
  type: About
  url: https://www.pocketgems.com/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pocketgems
- group: operate
  title: ''
  type: Support
  url: https://pocketgems-support.helpshift.com/hc/en/
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/VAzufMmXgA
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pocketgems.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pocketgems.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.pocketgems.com/jobs/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/pocket-gems_stock/
- group: build
  href: https://artifacts.apis.io/pocket-gems/packages/pocket-gems-packages.yml
  title: ''
  type: Packages
  url: packages/pocket-gems-packages.yml
- group: agent
  href: https://artifacts.apis.io/pocket-gems/llms/pocket-gems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pocket-gems-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pocket-gems/terms/pocket-gems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pocket-gems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pocket-gems/privacy/pocket-gems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pocket-gems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pocket-gems/eligibility/pocket-gems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pocket-gems-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pocket-gems/ai-preferences/pocket-gems-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pocket-gems-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pocket-gems/data-license/pocket-gems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pocket-gems-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Pocket Gems is an active mobile game studio (Episode, Episode XOXO, War Dragons) that ships consumer apps only — no api./developer./docs. host exists except docs.pocketgems.com, which 302s to an Okta/Google Workspace SSO login for internal Google Drive rather than to developer documentation.
  evidence:
  - status: 0
    url: https://api.pocketgems.com/
  - status: 302
    url: http://docs.pocketgems.com/
  - status: 404
    url: https://www.pocketgems.com/openapi.json
  - status: 404
    url: https://www.pocketgems.com/.well-known/agent-card.json
  - status: 404
    url: https://www.episodeinteractive.com/.well-known/agent-card.json
  - status: 200
    url: https://registry.npmjs.org/-/v1/search?text=%40pocketgems
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Pocket Gems is a San Francisco mobile games and interactive entertainment studio founded in 2009, employing over 200 people and backed by Sequoia Capital and Tencent. It builds and operates the Episode interactive-storytelling network, Episode XOXO, and the 3D real-time strategy title War Dragons on its proprietary mobile-first Mantis Engine, with products downloaded more than 325 million times. Pocket Gems ships consumer mobile applications rather than a developer-facing API program: there is no public developer portal, API reference, or machine-readable specification. Its public developer surface is a GitHub organization and four first-party Apache-2.0 Node.js libraries published to npm under the @pocketgems scope (the internal "Todea" service stack), plus an Episode Writer''s Portal used by story authors.'
image: https://www.pocketgems.com/wp-content/themes/pocketgems/assets/images/pocket-gems-logo@2x.png
layout: provider
modified: '2026-08-05'
name: Pocket Gems
nav: Providers
network: true
overview: 'Pocket Gems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile Games, Interactive Fiction, and Entertainment.


  Pocket Gems'' developer surface includes support and 16 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
  coverage:
    artifact_dirs: 13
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pocket-gems/pocket-gems-2026-09-02T151559.png
security:
- kind: domain-security
  name: Pocket Gems Domain Security
  slug: pocket-gems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pocket-gems
tags:
- Company
- Gaming
- Mobile Games
- Interactive Fiction
- Entertainment
- Mobile App
- Game Development
- Consumer Software
website: https://www.pocketgems.com/
---
