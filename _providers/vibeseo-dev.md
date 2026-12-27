---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vibeseo-dev/mcp/vibeseo-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/vibeseo-dev-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/vibeseo-dev/plans/vibeseo-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibeseo-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vibeseo-dev/llms/vibeseo-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibeseo-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/vibeseo-dev/well-known/vibeseo-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibeseo-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibeseo-dev/hosts/vibeseo-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibeseo-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibeseo.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibeseo.dev/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://vibeseo.dev/login
- group: auth
  href: https://artifacts.apis.io/vibeseo-dev/security/vibeseo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibeseo-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibeseo.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://vibeseo.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://vibeseo.dev/blog/
- group: commercial
  href: https://artifacts.apis.io/vibeseo-dev/terms/vibeseo-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vibeseo-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vibeseo-dev/privacy/vibeseo-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vibeseo-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vibeseo-dev/eligibility/vibeseo-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vibeseo-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vibeseo-dev/ai-preferences/vibeseo-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vibeseo-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vibeseo-dev/data-license/vibeseo-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vibeseo-dev-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or documentation pages.
  evidence:
  - status: 404
    url: https://api.vibeseo.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: VibeSEO provides an AI‑powered SEO platform that creates, publishes, and optimizes website content to rank highly on Google and emerging AI search assistants. The service offers automated article generation, keyword research, backlink analysis, and continuous monitoring of brand mentions across AI models like ChatGPT and Gemini. Pricing is usage‑based with credit packs, and the platform integrates with popular site builders and browsers to streamline SEO workflows for businesses of all sizes.
image: https://vibeseo.dev/brand/vibeseo-og.jpg
layout: provider
modified: '2026-10-30'
name: vibeseo-dev
nav: Providers
network: true
overview: 'vibeseo-dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, SEO, Marketing, and Automation.


  vibeseo-dev''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: vibeseo-dev Plans Pricing
  plan_count: 3
  slug: vibeseo-dev-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.31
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vibeseo-dev/vibeseo-dev-2026-11-03T145809.png
security:
- kind: domain-security
  name: vibeseo-dev Domain Security
  slug: vibeseo-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vibeseo-dev
tags:
- Company
- Artificial Intelligence
- SEO
- Marketing
- Automation
website: https://vibeseo.dev/
---
