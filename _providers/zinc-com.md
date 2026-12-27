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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zinc lets you search, buy, and return items from top online retailers via a single API.
  name: Zinc API
  slug: zinc-api
artifact_total: 4
asyncapis:
- description: ''
  name: Zinc Com Webhooks
  slug: zinc-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/zinc-com/mcp/zinc-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/zinc-com-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/zinc-com/asyncapi/zinc-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zinc-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/zinc-com/changelog/zinc-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zinc-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/zinc-com/conventions/zinc-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zinc-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/zinc-com/conventions/zinc-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zinc-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zinc-com/authentication/zinc-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zinc-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/zinc-com/conformance/zinc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zinc-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zinc-com/llms/zinc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zinc-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zinc-com/well-known/zinc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zinc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zinc-com/hosts/zinc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zinc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zinc-com/vendors/zinc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zinc-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/zinc-com/packages/zinc-com-packages.yml
  title: ''
  type: SDKs
  url: packages/zinc-com-packages.yml
- group: build
  href: https://artifacts.apis.io/zinc-com/packages/zinc-com-packages.yml
  title: ''
  type: Packages
  url: packages/zinc-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://app.zinc.com/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zinc.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.zinc.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zinc.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zinc.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zincio
- group: docs
  title: ''
  type: Documentation
  url: https://www.zinc.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.zinc.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.zinc.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zinc.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.zinc.com/developers
- group: auth
  href: https://artifacts.apis.io/zinc-com/security/zinc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zinc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://zinc.com
- group: commercial
  href: https://artifacts.apis.io/zinc-com/terms/zinc-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zinc-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zinc-com/privacy/zinc-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zinc-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zinc-com/eligibility/zinc-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zinc-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zinc-com/ai-preferences/zinc-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zinc-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zinc-com/data-license/zinc-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zinc-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zincio/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://zinc.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.zinc.com/.well-known/agent-skills/index.json
created: '2026-10-24'
description: Zinc provides an API that enables developers, agents, and businesses to search, purchase, track, and return products across thousands of online retailers in a single integration. The service supports automated procurement, gift messaging, and returns, and operates with a prefunded Zinc Wallet for payment.
image: https://www.zinc.com/opengraph-image?9566a34c69128f2e
layout: provider
modified: '2026-10-24'
name: Zinc
nav: Providers
network: true
overview: 'Zinc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E‑commerce API, Product Search, Order Automation, Retail Integration, and Procurement.


  The Zinc catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Zinc''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 27 more developer resources.'
random_paper: 0
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 55.1
    discoverability: 91.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zinc-com/zinc-com-2026-11-03T150530.png
security:
- kind: authentication
  name: Zinc Authentication
  slug: zinc-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zinc Domain Security
  slug: zinc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zinc-com
tags:
- E‑commerce API
- Product Search
- Order Automation
- Retail Integration
- Procurement
website: http://zinc.com
---
