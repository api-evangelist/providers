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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://cli.builditomi.com
  baseurl_source: declared
  description: BuildItOmi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: BuildItOmi API
  slug: builditomi-com-api
artifact_total: 5
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://help.builditomi.com/articles/omi-work-getting-started
- group: agent
  href: https://artifacts.apis.io/builditomi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/builditomi-com/cli/builditomi-com-cli.yml
  title: ''
  type: CLI
  url: cli/builditomi-com-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://work.builditomi.com/security
- group: design
  href: https://artifacts.apis.io/builditomi-com/rules/builditomi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/builditomi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/builditomi-com/vocabulary/builditomi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/builditomi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/builditomi-com/conformance/builditomi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/builditomi-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/builditomi-com/vendors/builditomi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/builditomi-com-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/builditomi-com/plans/builditomi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/builditomi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/builditomi-com/llms/builditomi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/builditomi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/builditomi-com/hosts/builditomi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/builditomi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/builditomi-com/packages/builditomi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/builditomi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/builditomi-com/packages/builditomi-com-packages.yml
  title: ''
  type: Packages
  url: packages/builditomi-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.builditomi.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://builditomi.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.builditomi.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.builditomi.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://builditomi.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cli.builditomi.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://builditomi.com/news
- group: start
  title: ''
  type: Login
  url: https://auth.builditomi.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://builditomi.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://cli.builditomi.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://auth.builditomi.com/signup
- group: auth
  href: https://artifacts.apis.io/builditomi-com/security/builditomi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builditomi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://builditomi.com
- group: docs
  title: ''
  type: Documentation
  url: https://cli.builditomi.com/docs
coverage:
  checked: '2026-12-06'
  detail: BuildItOmi publishes product docs for Omi CLI at cli.builditomi.com/docs and an llms.txt, but no public REST API reference or OpenAPI on its own hosts (cli.builditomi.com/openapi.json 404; api.builditomi.com does not resolve), so the OpenAPI submitted by email cannot be verified as published.
  evidence:
  - status: 404
    url: https://cli.builditomi.com/openapi.json
  - status: 404
    url: https://builditomi.com/openapi.json
  - status: 200
    url: https://cli.builditomi.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: BuildItOmi provides AI‑powered development tools that let users create websites, automate software builds, and manage work workflows. Its flagship products—Omi Build, Omi CLI, and Omi Work—combine generative AI with low‑code interfaces to accelerate application delivery, streamline code engineering, and orchestrate task execution. The platform offers a freemium model with usage credits and integrates with popular services via RESTful APIs.
image: https://builditomi.com/og-1200x630.png
layout: provider
modified: '2026-12-06'
name: BuildItOmi
nav: Providers
network: true
overview: 'BuildItOmi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include App Builder, AI Gateway, Usage Credits, Low-Code, and Generative AI.


  The BuildItOmi catalog on APIs.io includes 1 Spectral governance ruleset.


  BuildItOmi''s developer surface includes getting-started guide, CLI, support, pricing, changelog, signup flow, documentation, and 20 more developer resources.'
plans:
- name: BuildItOmi Plans Pricing
  plan_count: 5
  slug: builditomi-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: BuildItOmi API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: builditomi-com-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 17.9
      score: 23.8
      weight: 0.15
    base: 39.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 47.0
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 40.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BuildItOmi Domain Security
  slug: builditomi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-install-sh
  slug: builditomi-com-get-install-sh
  url: https://artifacts.apis.io/builditomi-com/skills/builditomi-com-get-install-sh.md
slug: builditomi-com
tags:
- App Builder
- AI Gateway
- Usage Credits
- Low-Code
- Generative AI
- Automation
website: https://builditomi.com
---
