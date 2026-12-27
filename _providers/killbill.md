---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kill Bill is an open-source billing and payments platform offering a flexible modular architecture for subscription billing, invoicing, and payment processing.
  name: Kill Bill API
  slug: kill-bill-api
- description: Kill Bill is an open-source billing and payments platform
  name: Kill Bill Api API
  slug: kill-bill-api-api
artifact_total: 7
asyncapis:
- description: ''
  name: Killbill Webhooks
  slug: killbill-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/killbill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/killbill/plans/killbill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/killbill-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/killbill/rules/killbill-rules.yml
  title: ''
  type: Spectral
  url: rules/killbill-rules.yml
- group: design
  href: https://artifacts.apis.io/killbill/vocabulary/killbill-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/killbill-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/killbill/asyncapi/killbill-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/killbill-webhooks.yml
- group: design
  href: https://artifacts.apis.io/killbill/data-model/killbill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/killbill-data-model.yml
- group: operate
  href: https://artifacts.apis.io/killbill/changelog/killbill-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/killbill-changelog.yml
- group: auth
  href: https://artifacts.apis.io/killbill/authentication/killbill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/killbill-authentication.yml
- group: design
  href: https://artifacts.apis.io/killbill/errors/killbill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/killbill-problem-types.yml
- group: design
  href: https://artifacts.apis.io/killbill/conformance/killbill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/killbill-conformance.yml
- group: agent
  href: https://artifacts.apis.io/killbill/llms/killbill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/killbill-llms.txt
- group: other
  href: https://artifacts.apis.io/killbill/hosts/killbill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/killbill-hosts.yml
- group: other
  href: https://artifacts.apis.io/killbill/vendors/killbill-vendors.yml
  title: ''
  type: Vendors
  url: vendors/killbill-vendors.yml
- group: build
  href: https://artifacts.apis.io/killbill/packages/killbill-packages.yml
  title: ''
  type: SDKs
  url: packages/killbill-packages.yml
- group: build
  href: https://artifacts.apis.io/killbill/packages/killbill-packages.yml
  title: ''
  type: Packages
  url: packages/killbill-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://killbill.io/aviate/security
- group: other
  title: ''
  type: Leadership
  url: https://killbill.io/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://killbill.io/whats-new
- group: auth
  href: https://artifacts.apis.io/killbill/security/killbill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/killbill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://killbill.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.killbill.io/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.killbill.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.killbill.io/latest/getting_started.html
- group: operate
  title: ''
  type: Support
  url: https://killbill.io/support
- group: company
  title: ''
  type: Blog
  url: https://blog.killbill.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/killbill
- group: commercial
  title: ''
  type: Pricing
  url: https://killbill.io/pricing
created: '2026-11-15'
description: Kill Bill is an open-source billing and payments platform that provides a flexible, modular architecture for subscription billing, usage‑based pricing, invoicing, and payment processing. It supports multi‑tenant deployments, extensive plugin ecosystem, and integrates with major payment gateways. The platform offers both self‑hosted and cloud‑hosted options, comprehensive documentation, and client libraries for Java, Ruby, PHP, Python, JavaScript, and Go, enabling developers to build scalable billing solutions for SaaS, marketplaces, fintech, and enterprise use cases.
image: https://killbill.io/images/og-image.png
layout: provider
modified: '2026-11-15'
name: Kill Bill
nav: Providers
network: true
overview: 'Kill Bill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Billing, Payments, Subscription Billing, Usage Metering, and Open Source.


  The Kill Bill catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kill Bill''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 20 more developer resources.'
plans:
- name: Kill Bill Plans Pricing
  plan_count: 2
  slug: killbill-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Kill Bill API Rules
  rule_count: 36
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 4
  slug: killbill-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 19.5
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 39.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.76
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 39.0
    developer_ergonomics: 52.8
    discoverability: 66.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/killbill/killbill-2026-12-08T222750.png
security:
- kind: authentication
  name: Kill Bill Authentication
  slug: killbill-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Kill Bill Domain Security
  slug: killbill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: killbill
tags:
- Billing
- Payments
- Subscription Billing
- Usage Metering
- Open Source
- Enterprise Revenue Platform
- Fintech
website: https://killbill.io/
---
