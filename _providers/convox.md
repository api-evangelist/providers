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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Convox platform API documentation
  name: Convox API
  slug: convox-api-2
- description: Convox API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Convox API
  slug: convox-api
artifact_total: 6
asyncapis:
- description: ''
  name: Convox Webhooks
  slug: convox-webhooks
common:
- group: design
  href: https://artifacts.apis.io/convox/rules/convox-rules.yml
  title: ''
  type: Spectral
  url: rules/convox-rules.yml
- group: design
  href: https://artifacts.apis.io/convox/vocabulary/convox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convox-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/convox/asyncapi/convox-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/convox-webhooks.yml
- group: build
  href: https://artifacts.apis.io/convox/cli/convox-cli.yml
  title: ''
  type: CLI
  url: cli/convox-cli.yml
- group: auth
  href: https://artifacts.apis.io/convox/authentication/convox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convox-authentication.yml
- group: design
  href: https://artifacts.apis.io/convox/conformance/convox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convox-conformance.yml
- group: other
  href: https://artifacts.apis.io/convox/hosts/convox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convox-hosts.yml
- group: build
  href: https://artifacts.apis.io/convox/packages/convox-packages.yml
  title: ''
  type: SDKs
  url: packages/convox-packages.yml
- group: build
  href: https://artifacts.apis.io/convox/packages/convox-packages.yml
  title: ''
  type: Packages
  url: packages/convox-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.convox.com/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/convox/security/convox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convox-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.convox.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.convox.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.convox.com/blog
- group: company
  title: ''
  type: About
  url: https://www.convox.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.convox.com/contact-sales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convox.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.convox.com/terms-of-use
coverage:
  checked: '2026-11-30'
  detail: Docs site returns only a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://docs.convox.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Convox provides a Platform-as-a-Service (PaaS) that lets developers deploy, scale, and manage applications on their own AWS, GCP, or Azure accounts. It automates infrastructure provisioning, continuous delivery, and monitoring, enabling teams to focus on code while the platform handles scaling, security compliance, and cost optimization. Convox offers a developer-friendly experience with built-in CI/CD pipelines, auto‑scaling, and integrations for popular frameworks such as Laravel, Django, Next.js, and Spring Boot. The service targets modern cloud‑native workloads, including AI workloads, and provides enterprise features like private networking and custom pricing.
layout: provider
modified: '2026-11-29'
name: Convox
nav: Providers
network: true
overview: 'Convox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Convox catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Convox''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Convox API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: convox-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 18.1
    developer_ergonomics: 51.2
    discoverability: 44.6
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Convox Authentication
  slug: convox-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Convox Domain Security
  slug: convox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: convox
tags:
- Company
---
