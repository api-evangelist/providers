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
    auth_clarity: false
    cli: half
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Intellischool API used to manage and interact with the platform, documented at the API reference page.
  name: Intellischool API
  slug: intellischool-api-2
- description: 'Intellischool API as documented publicly: 96 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Intellischool API
  slug: intellischool-api
artifact_total: 7
asyncapis:
- description: ''
  name: Intellischool Webhooks
  slug: intellischool-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/intellischool/plans/intellischool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intellischool-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intellischool/rules/intellischool-rules.yml
  title: ''
  type: Spectral
  url: rules/intellischool-rules.yml
- group: design
  href: https://artifacts.apis.io/intellischool/vocabulary/intellischool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intellischool-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intellischool/asyncapi/intellischool-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/intellischool-webhooks.yml
- group: build
  href: https://artifacts.apis.io/intellischool/cli/intellischool-cli.yml
  title: ''
  type: CLI
  url: cli/intellischool-cli.yml
- group: auth
  href: https://artifacts.apis.io/intellischool/security/intellischool-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/intellischool-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/intellischool/conformance/intellischool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intellischool-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intellischool/llms/intellischool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intellischool-llms.txt
- group: auth
  href: https://artifacts.apis.io/intellischool/well-known/intellischool-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intellischool-security.txt
- group: auth
  href: https://artifacts.apis.io/intellischool/well-known/intellischool-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intellischool-help-security.txt
- group: auth
  href: https://artifacts.apis.io/intellischool/well-known/intellischool-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intellischool-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/intellischool/well-known/intellischool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intellischool-well-known.yml
- group: other
  href: https://artifacts.apis.io/intellischool/hosts/intellischool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intellischool-hosts.yml
- group: other
  href: https://artifacts.apis.io/intellischool/vendors/intellischool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intellischool-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.intellischool.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.intellischool.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intelliscl
- group: company
  title: ''
  type: Blog
  url: https://blog.intellischool.co
- group: start
  title: ''
  type: GettingStarted
  url: https://intellischool.co/docs/117047298-quick-start-guide
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.intellischool.net
- group: auth
  href: https://artifacts.apis.io/intellischool/security/intellischool-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intellischool-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intellischool/security/intellischool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellischool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intellischool.co/
- group: docs
  title: ''
  type: Documentation
  url: https://intellischool.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://intellischool.co/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://intellischool.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://intellischool.co/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intellischool.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intellischool.co/terms
coverage:
  checked: '2026-11-15'
  detail: API reference page is HTML without a downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://intellischool.co/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Intellischool provides an AI‑powered data foundation for K‑12 schools, integrating SIS, LMS, assessment and other systems into a governed lakehouse. Their platform offers role‑aware access, analytics dashboards, and embedded AI tools to help educators, administrators and data teams gain insights while ensuring privacy and compliance.
layout: provider
modified: '2026-11-15'
name: Intellischool
nav: Providers
network: true
overview: 'Intellischool is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Artificial Intelligence, Data, and Software-as-a-Service.


  The Intellischool catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Intellischool''s developer surface includes CLI, engineering blog, getting-started guide, documentation, API reference, pricing, support, and 22 more developer resources.'
plans:
- name: Intellischool Plans Pricing
  plan_count: 6
  slug: intellischool-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Intellischool API Rules
  rule_count: 29
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 3
  slug: intellischool-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 18.4
      score: 30.0
      weight: 0.15
    base: 41.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.68
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 18.6
    developer_ergonomics: 48.8
    discoverability: 71.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.7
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellischool/intellischool-2026-12-08T220929.png
security:
- kind: domain-security
  name: Intellischool Domain Security
  slug: intellischool-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Intellischool Vulnerability Disclosure
  slug: intellischool-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: intellischool
tags:
- Company
- Education
- Artificial Intelligence
- Data
- Software-as-a-Service
- K-12
website: https://intellischool.co/
---
