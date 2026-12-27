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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Appllama provides a platform to discover app designs via its documentation and pricing pages.
  name: Appllama API
  slug: appllama-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/appllama-io/plans/appllama-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appllama-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/appllama-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/appllama-io/llms/appllama-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appllama-io-llms.txt
- group: other
  href: https://artifacts.apis.io/appllama-io/hosts/appllama-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appllama-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/appllama-io/vendors/appllama-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appllama-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://appllama.io/flows/news
- group: other
  title: ''
  type: Leadership
  url: https://appllama.io/flows/team
- group: docs
  title: ''
  type: Documentation
  url: https://appllama.io/flows/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://appllama.io/flows/onboarding
- group: auth
  href: https://artifacts.apis.io/appllama-io/security/appllama-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appllama-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appllama.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://appllama.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appllama.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appllama.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://appllama.io/support
- group: commercial
  href: https://artifacts.apis.io/appllama-io/terms/appllama-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appllama-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appllama-io/privacy/appllama-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appllama-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appllama-io/eligibility/appllama-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appllama-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appllama-io/ai-preferences/appllama-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appllama-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/appllama-io/data-license/appllama-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appllama-io-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite documentation pages.
  evidence:
  - status: 404
    url: https://api.appllama.io/openapi.json
  - status: 404
    url: https://appllama.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Appllama provides a platform to discover winning app designs and build your own applications. It offers access to over 82,900 screens from more than 1,800 top-grossing iOS apps, covering categories such as Health & Fitness, Productivity, Education, and Entertainment. Users can explore pricing, screens, flows, UI elements, and leverage the MCP (Mobile Component Platform) to integrate designs into their products. The service includes a free tier, Pro Studio subscription, and extensive resources like documentation, pricing details, terms, privacy policy, and support.
image: https://appllama.io/og.png
layout: provider
modified: '2026-11-01'
name: Appllama
nav: Providers
network: true
overview: 'Appllama is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design, UI/UX, Mobile, Screens, and Marketplace.


  Appllama''s developer surface includes documentation, getting-started guide, pricing, support, and 16 more developer resources.'
plans:
- name: Appllama Plans Pricing
  plan_count: 4
  slug: appllama-io-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 26.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.06
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appllama-io/appllama-io-2026-12-08T192740.png
security:
- kind: domain-security
  name: Appllama Domain Security
  slug: appllama-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: appllama-io
tags:
- Design
- UI/UX
- Mobile
- Screens
- Marketplace
website: https://appllama.io/
---
