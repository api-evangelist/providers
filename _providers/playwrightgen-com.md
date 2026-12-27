---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/playwrightgen-com/plans/playwrightgen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playwrightgen-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/playwrightgen-com/hosts/playwrightgen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/playwrightgen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/playwrightgen-com/vendors/playwrightgen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/playwrightgen-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hmamut39
- group: auth
  href: https://artifacts.apis.io/playwrightgen-com/security/playwrightgen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playwrightgen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playwrightgen.com/
- group: docs
  title: ''
  type: APIReference
  url: https://playwrightgen.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://playwrightgen.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playwrightgen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playwrightgen.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://playwrightgen.com/sign-up
- group: company
  title: ''
  type: About
  url: https://playwrightgen.com/about
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.playwrightgen.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PlaywrightGen is an independent, single‑developer product that automatically generates end‑to‑end Playwright tests from any live web page. It reads a URL, creates a test, runs it in a real browser, and iterates until the test passes, providing evidence‑backed verification for release decisions. The tool is free to try without an account and offers a preview mode for quality‑engineering workflows, with paid plans for production use.
image: https://playwrightgen.com/opengraph-image?da586f94d6e129cd
layout: provider
modified: '2026-11-21'
name: PlaywrightGen
nav: Providers
network: true
overview: 'PlaywrightGen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, Automation, Playwright, and Quality.


  PlaywrightGen''s developer surface includes API reference, pricing, signup flow, and 9 more developer resources.'
plans:
- name: PlaywrightGen Plans Pricing
  plan_count: 1
  slug: playwrightgen-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlaywrightGen Domain Security
  slug: playwrightgen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playwrightgen-com
tags:
- Company
- Testing
- Automation
- Playwright
- Quality
website: https://playwrightgen.com/
---
