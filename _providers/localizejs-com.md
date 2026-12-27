---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Localize Agentic Access
  operation_count: 47
  slug: localizejs-com-agentic-access
  summary_line: 47 operations · 26 acting
api_count: 3
apis:
- baseURL: https://api.localizejs.com/v2.0
  baseurl_source: declared
  description: The Languages API from Localize — 1 operation(s) for languages.
  name: Localize Languages API
  slug: localizejs-com-languages-api
- baseURL: https://api.localizejs.com/v2.0
  baseurl_source: declared
  description: The Projects API from Localize — 20 operation(s) for projects.
  name: Localize Projects API
  slug: localizejs-com-projects-api
- baseURL: https://api.localizejs.com/v2.0
  baseurl_source: declared
  description: The Team Members API from Localize — 5 operation(s) for team members.
  name: Localize Team Members API
  slug: localizejs-com-team-members-api
- baseURL: https://api.localizejs.com/v2.0
  baseurl_source: declared
  description: The User Groups API from Localize — 7 operation(s) for user groups.
  name: Localize User Groups API
  slug: localizejs-com-user-groups-api
artifact_total: 11
asyncapis:
- description: ''
  name: Localizejs Com Webhooks
  slug: localizejs-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/localizejs-com/agentic-access/localizejs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/localizejs-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/localizejs-com/plans/localizejs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localizejs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/localizejs-com/rules/localizejs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/localizejs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/localizejs-com/vocabulary/localizejs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/localizejs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/localizejs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/localizejs-com/asyncapi/localizejs-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/localizejs-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/localizejs-com/cli/localizejs-com-cli.yml
  title: ''
  type: CLI
  url: cli/localizejs-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/localizejs-com/authentication/localizejs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localizejs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/localizejs-com/errors/localizejs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/localizejs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/localizejs-com/conformance/localizejs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localizejs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/localizejs-com/llms/localizejs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localizejs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/localizejs-com/well-known/localizejs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/localizejs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/localizejs-com/hosts/localizejs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localizejs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/localizejs-com/vendors/localizejs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/localizejs-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/localizejs-com/packages/localizejs-com-packages.yml
  title: ''
  type: SDKs
  url: packages/localizejs-com-packages.yml
- group: build
  href: https://artifacts.apis.io/localizejs-com/packages/localizejs-com-packages.yml
  title: ''
  type: Packages
  url: packages/localizejs-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.localizejs.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localizejs.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.localizejs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localizejs.com/legal/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://localizejs.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://localizejs.com/company/team
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.localizejs.com/docs/multi-site-deployment-environment
- group: docs
  title: ''
  type: Documentation
  url: https://developers.localizejs.com/
- group: auth
  href: https://artifacts.apis.io/localizejs-com/security/localizejs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localizejs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localizejs.com/
created: '2026-11-16'
description: Localize provides a cloud‑based, no‑code translation and localization platform that enables developers to translate web apps, mobile apps, websites and documents. Leveraging AI‑driven workflows, it streamlines global user experiences, supports over 200 languages, and offers real‑time collaboration for teams to manage content across multiple locales efficiently.
image: https://assets.localizecdn.com/uploads/1677101370787.png
layout: provider
modified: '2026-11-16'
name: Localize
nav: Providers
network: true
overview: 'Localize publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Languages API, Projects API, Team Members API, and 1 more. Tagged areas include Company, Localization, Translation, and Software-as-a-Service.


  The Localize catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Localize''s developer surface includes CLI, authentication, support, pricing, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Localize Plans Pricing
  plan_count: 1
  slug: localizejs-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Localize API Rules
  rule_count: 42
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 7
  slug: localizejs-com-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 42.4
    discoverability: 82.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/localizejs-com/localizejs-com-2026-12-08T225120.png
security:
- kind: authentication
  name: Localize Authentication
  slug: localizejs-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Localize Domain Security
  slug: localizejs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: localizejs-com-import-export-untagged-resources
  slug: localizejs-com-import-export-untagged-resources
  url: https://artifacts.apis.io/localizejs-com/skills/localizejs-com-import-export-untagged-resources.md
slug: localizejs-com
tags:
- Company
- Localization
- Translation
- Software-as-a-Service
website: https://localizejs.com/
---
