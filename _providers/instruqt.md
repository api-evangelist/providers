---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Instruqt platform, documented at the developer portal.
  name: Instruqt API
  slug: instruqt-api-2
- baseURL: https://play.instruqt.com
  baseurl_source: declared
  description: Instruqt API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: Instruqt API
  slug: instruqt-api
artifact_total: 9
asyncapis:
- description: ''
  name: Instruqt Webhooks
  slug: instruqt-webhooks
common:
- group: design
  href: https://artifacts.apis.io/instruqt/rules/instruqt-rules.yml
  title: ''
  type: Spectral
  url: rules/instruqt-rules.yml
- group: design
  href: https://artifacts.apis.io/instruqt/json-ld/instruqt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instruqt-context.jsonld
- group: design
  href: https://artifacts.apis.io/instruqt/vocabulary/instruqt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instruqt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instruqt/asyncapi/instruqt-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/instruqt-webhooks.yml
- group: design
  href: https://artifacts.apis.io/instruqt/data-model/instruqt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instruqt-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://instruqt.com/compliance
- group: auth
  href: https://artifacts.apis.io/instruqt/security/instruqt-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/instruqt-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/instruqt/conformance/instruqt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instruqt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instruqt/llms/instruqt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instruqt-llms.txt
- group: agent
  href: https://artifacts.apis.io/instruqt/well-known/instruqt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instruqt-well-known.yml
- group: other
  href: https://artifacts.apis.io/instruqt/hosts/instruqt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instruqt-hosts.yml
- group: other
  href: https://artifacts.apis.io/instruqt/vendors/instruqt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instruqt-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://instruqt.com/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instruqt.com/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://instruqt.com/feature/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instruqt.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instruqt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://instruqt.com/glossary/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://instruqt.com/glossary/customer-onboarding
- group: auth
  href: https://artifacts.apis.io/instruqt/security/instruqt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/instruqt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/instruqt/security/instruqt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/instruqt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/instruqt/security/instruqt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instruqt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instruqt.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.instruqt.com
- group: commercial
  title: ''
  type: Pricing
  url: https://instruqt.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://instruqt.com/blog
- group: operate
  title: ''
  type: Support
  url: https://instruqt.com/resource-center
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/instruqt/ai-plugins
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.instruqt.com/mcp
  - status: 401
    url: https://play.instruqt.com/graphql
  - status: 200
    url: https://instruqt.com
  - status: 403
    url: https://equityzen.com/company/instruqt
  reason: partner-login
  state: gated
created: '2026-12-04'
description: Instruqt provides a hands‑on learning platform that lets product teams create, share, and measure interactive labs for software demos, training, and developer onboarding. The platform offers lab‑as‑code, disposable cloud environments, AI‑assisted authoring, and embeddable experiences, helping marketing, sales, and education teams generate qualified leads and accelerate product adoption.
image: https://cdn.prod.website-files.com/630ca01fa9cb3c92ec13b5c3/6ab6886e90cce769ed3c1619_Instruqt_OpenGraph_2x.webp
json_schemas:
- name: PostGraphqlResponse
  property_count: 1
  slug: instruqt-post-graphql-response
jsonld:
- class_count: 1
  name: Instruqt Context
  property_count: 1
  slug: instruqt-context
layout: provider
modified: '2026-12-04'
name: Instruqt
nav: Providers
network: true
overview: 'Instruqt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hands-on, Developers, Learning, and Software-as-a-Service.


  The Instruqt catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Instruqt''s developer surface includes sandbox, getting-started guide, documentation, pricing, engineering blog, support, and 22 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Instruqt API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: instruqt-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 38.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 27.3
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instruqt/instruqt-2026-12-08T220826.png
security:
- kind: domain-security
  name: Instruqt Domain Security
  slug: instruqt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Instruqt Vulnerability Disclosure
  slug: instruqt-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Instruqt Trust Center
  slug: instruqt-trust-center
  summary_line: SOC 2
slug: instruqt
tags:
- Company
- Hands-on
- Developers
- Learning
- Software-as-a-Service
website: https://instruqt.com
---
