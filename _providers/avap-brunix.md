---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    cli: quarter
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AVAP BRUNIX is an AI copilot integrated into the AVAP framework, providing intelligent assistance for API development, code generation, testing automation, and API lifecycle management.
  name: AVAP BRUNIX
  slug: avap-brunix
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/avap-brunix/finops/avap-brunix-finops.yml
  title: ''
  type: FinOps
  url: finops/avap-brunix-finops.yml
- group: auth
  href: https://artifacts.apis.io/avap-brunix/security/avap-brunix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avap-brunix-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.avapframework.com/
- group: company
  title: ''
  type: Website
  url: https://www.avapframework.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avap-framework/
- group: agent
  title: ''
  type: LlmsText
  url: https://avapframework.com/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.avapframework.com/
- group: docs
  title: ''
  type: Documentation
  url: https://avap.ai/brunix
- group: operate
  title: ''
  type: Support
  url: https://avap.ai/support
- group: company
  title: ''
  type: Blog
  url: https://avap.ai/resources/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://avap.ai/resources/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://avap.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://avapid.com/Register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avap.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/101OBEX-CORP
- group: build
  href: https://artifacts.apis.io/avap-brunix/packages/avap-brunix-packages.yml
  title: ''
  type: Packages
  url: packages/avap-brunix-packages.yml
- group: build
  href: https://artifacts.apis.io/avap-brunix/cli/avap-brunix-cli.yml
  title: ''
  type: CLI
  url: cli/avap-brunix-cli.yml
- group: commercial
  href: https://artifacts.apis.io/avap-brunix/plans/avap-brunix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avap-brunix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/avap-brunix/rate-limits/avap-brunix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avap-brunix-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/avap-brunix/changelog/avap-brunix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avap-brunix-changelog.yml
- group: agent
  href: https://artifacts.apis.io/avap-brunix/llms/avap-brunix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avap-brunix-llms.txt
- group: other
  href: https://artifacts.apis.io/avap-brunix/privacy/avap-brunix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avap-brunix-privacy-policy.yml
created: '2025-05-02'
description: AVAP BRUNIX is an AI-powered API development platform that serves as a copilot for developers, integrating artificial intelligence directly into the core of the AVAP framework to enhance efficiency and productivity in API development, testing, and management.
finops:
- has_sources: false
  method: generated
  name: AVAP BRUNIX Finops
  primary_unit: request
  service_category: API
  slug: avap-brunix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avap-brunix.png
layout: provider
modified: '2026-04-19'
name: AVAP BRUNIX
nav: Providers
network: true
overview: 'AVAP BRUNIX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, API Development, Developer Tools, Low-Code, and Automation.


  AVAP BRUNIX''s developer surface includes developer portal, documentation, support, engineering blog, pricing, signup flow, CLI, and 15 more developer resources.'
plans:
- name: AVAP BRUNIX Plans Pricing
  plan_count: 9
  slug: avap-brunix-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: AVAP BRUNIX Rate Limits
  slug: avap-brunix-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 22.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avap-brunix/avap-brunix-2026-06-20T172724.png
security:
- kind: domain-security
  name: AVAP BRUNIX Domain Security
  slug: avap-brunix-domain-security
  summary_line: TLSv1.2 · HSTS
slug: avap-brunix
tags:
- Artificial Intelligence
- API Development
- Developer Tools
- Low-Code
- Automation
website: https://www.avapframework.com/
---
