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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SecretCarousel provides a secret vault API as described in the API Reference.
  name: SecretCarousel API
  slug: secretcarousel-api
- description: 'SecretCarousel API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SecretCarousel API
  slug: secretcarousel-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/secretcarousel-com/rules/secretcarousel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/secretcarousel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/secretcarousel-com/vocabulary/secretcarousel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/secretcarousel-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/secretcarousel-com/conformance/secretcarousel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secretcarousel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/secretcarousel-com/llms/secretcarousel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secretcarousel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/secretcarousel-com/hosts/secretcarousel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secretcarousel-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/secretcarousel-com/packages/secretcarousel-com-packages.yml
  title: ''
  type: SDKs
  url: packages/secretcarousel-com-packages.yml
- group: build
  href: https://artifacts.apis.io/secretcarousel-com/packages/secretcarousel-com-packages.yml
  title: ''
  type: Packages
  url: packages/secretcarousel-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.secretcarousel.com/
- group: auth
  href: https://artifacts.apis.io/secretcarousel-com/security/secretcarousel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secretcarousel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secretcarousel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://secretcarousel.com/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secretcarousel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secretcarousel.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://secretcarousel.com/docs/quickstart.html
coverage:
  checked: '2026-11-24'
  detail: API reference page exists but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is published.
  evidence:
  - status: 200
    url: https://secretcarousel.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SecretCarousel provides an agent‑first secret vault that stores credentials and API keys securely with zero‑knowledge encryption. Agents can rotate secrets, share keys, and integrate with tools like Claude, Cursor, and Aider. The platform eliminates .env files and plain‑text credentials in logs, offering CLI and SDKs for seamless secret management across development workflows.
image: https://secretcarousel.com/public/og-image.png
layout: provider
modified: '2026-11-23'
name: SecretCarousel
nav: Providers
network: true
overview: 'SecretCarousel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agent-first, Zero Knowledge, Credential Rotation, Audit Trail, and Software-as-a-Service.


  The SecretCarousel catalog on APIs.io includes 1 Spectral governance ruleset.


  SecretCarousel''s developer surface includes API reference, getting-started guide, and 12 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: SecretCarousel API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: secretcarousel-com-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 22.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    conformance: derived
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SecretCarousel Domain Security
  slug: secretcarousel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: secretcarousel-com
tags:
- Agent-first
- Zero Knowledge
- Credential Rotation
- Audit Trail
- Software-as-a-Service
website: https://secretcarousel.com/
---
