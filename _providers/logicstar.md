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
  href: https://artifacts.apis.io/logicstar/plans/logicstar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logicstar-plans-pricing.yml
- group: other
  title: Snyk
  type: ParentCompany
  url: https://apis.io/providers/snyk/
- group: company
  title: ''
  type: Website
  url: https://logicstar.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://logicstar.ai/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://logicstar.ai/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://logicstar.ai/documentation/logicstar-5-minutes-account-setup-and-integrations
- group: company
  title: ''
  type: Blog
  url: https://logicstar.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logic-star-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://logicstar.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.logicstar.ai
- group: operate
  title: ''
  type: Support
  url: https://logicstar.ai/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logicstar.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logicstar.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.logicstar.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/logicstar-ai/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/5aEt69pwuc
- group: auth
  href: https://artifacts.apis.io/logicstar/security/logicstar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logicstar-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/logicstar/llms/logicstar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logicstar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/logicstar/terms/logicstar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/logicstar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/logicstar/privacy/logicstar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logicstar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/logicstar/compliance/logicstar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/logicstar-compliance.yml
- group: other
  href: https://artifacts.apis.io/logicstar/eligibility/logicstar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/logicstar-eligibility.yml
created: '2026-07-17'
description: 'LogicStar is an AI platform for autonomous software maintenance. Its AI agent investigates, reproduces, and fixes real bugs from a development team''s backlog: it reproduces each bug with a failing test that proves the issue is real, then validates that a proposed fix actually resolves it before opening a pull request, keeping a human in the loop for review. LogicStar connects to a team''s stack through integrations such as GitLab and Sentry rather than a public developer API. Founded in 2024 in Zurich by Boris Paskalev, Veselin Raychev, Mark Mueller, and Prof. Dr. Martin Vechev — the team behind DeepCode.ai (acquired by Snyk, now Snyk Code) and a spin-out of INSAIT/ETH Zurich — and backed by Northzone. As of this writing the product is in alpha with design partners and supports Python, with TypeScript, JavaScript, and Java support announced as coming soon.'
image: https://cdn.prod.website-files.com/6874a121b954d55798d6f879/69c149b77d207b9aaa9f6597_og.png
layout: provider
modified: '2026-07-20'
name: Logicstar
nav: Providers
network: true
overview: 'Logicstar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Artificial Intelligence, AI Agents, and Software Maintenance.


  Logicstar''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: Logicstar Plans Pricing
  plan_count: 5
  slug: logicstar-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 26.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 26.0
  provenance: null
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
screenshot: https://apis.io/screenshots/logicstar/logicstar-2026-07-25T225457.png
security:
- kind: domain-security
  name: Logicstar Domain Security
  slug: logicstar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: logicstar
tags:
- Company
- Enterprise
- Artificial Intelligence
- AI Agents
- Software Maintenance
- Bug Fixing
- Developer Tools
- Code Quality
website: https://logicstar.ai
---
