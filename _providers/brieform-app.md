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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/brieform-app/plans/brieform-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brieform-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brieform-app/changelog/brieform-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brieform-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/brieform-app/llms/brieform-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brieform-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/brieform-app/mcp/brieform-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brieform-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brieform-app/well-known/brieform-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brieform-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/brieform-app/hosts/brieform-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brieform-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/brieform-app/vendors/brieform-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brieform-app-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://brieform.app/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brieform.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://brieform.app/register
- group: auth
  title: ''
  type: Security
  url: https://brieform.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brieform.app/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://brieform.app/changelog
- group: auth
  href: https://artifacts.apis.io/brieform-app/security/brieform-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brieform-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brieform.app/
- group: docs
  title: ''
  type: Documentation
  url: https://brieform.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://brieform.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://brieform.app/blog
- group: other
  title: ''
  type: SignIn
  url: https://brieform.app/login
- group: commercial
  href: https://artifacts.apis.io/brieform-app/terms/brieform-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brieform-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brieform-app/privacy/brieform-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brieform-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brieform-app/eligibility/brieform-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brieform-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brieform-app/ai-preferences/brieform-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brieform-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brieform-app/data-license/brieform-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brieform-app-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation is HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://brieform.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Brieform is an AI‑powered form builder that lets you describe a form to your favorite large language model (Claude, ChatGPT, Cursor, etc.) and automatically creates a shareable web form. The form works like any normal web page, and responses can be read back into the AI for further processing. It offers a free tier to get started and integrates with multiple AI platforms.
image: https://brieform.app/opengraph-image?ac8f4f79061d0914
layout: provider
mcp_servers:
- description: Remote MCP server at brieform.app requiring OAuth.
  name: Brieform MCP Server
  slug: brieform-app-mcp-yml
modified: '2026-11-03'
name: Brieform
nav: Providers
network: true
overview: 'Brieform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Form Builder, Freelancers, Agencies, Web Forms, and No-Code.


  Brieform''s developer surface includes changelog, signup flow, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Brieform Plans Pricing
  plan_count: 3
  slug: brieform-app-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 27.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brieform Domain Security
  slug: brieform-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: brieform-app
tags:
- Form Builder
- Freelancers
- Agencies
- Web Forms
- No-Code
website: https://brieform.app/
---
