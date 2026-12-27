---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://llms-txt-validator.dev/terms
- group: agent
  href: https://artifacts.apis.io/llms-txt-validator-dev/llms/llms-txt-validator-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llms-txt-validator-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/llms-txt-validator-dev/a2a/llms-txt-validator-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/llms-txt-validator-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/llms-txt-validator-dev/well-known/llms-txt-validator-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/llms-txt-validator-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/llms-txt-validator-dev/well-known/llms-txt-validator-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/llms-txt-validator-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/llms-txt-validator-dev/hosts/llms-txt-validator-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llms-txt-validator-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llms-txt-validator.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llms-txt-validator.dev/privacy
- group: auth
  href: https://artifacts.apis.io/llms-txt-validator-dev/security/llms-txt-validator-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/llms-txt-validator-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/llms-txt-validator-dev/security/llms-txt-validator-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llms-txt-validator-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llms-txt-validator.dev/
coverage:
  checked: '2026-11-17'
  detail: API reference page https://llms-txt-validator.dev/api returns HTML with no OpenAPI/Swagger spec.
  evidence:
  - status: 200
    url: https://llms-txt-validator.dev/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: The llms.txt Validator is a fast, free online tool that checks any site’s llms.txt against the official specification. It validates structure, verifies every link’s reachability, and provides clear fixes. No signup or storage is required, and the service runs as a single Go binary for quick performance.
image: https://llms-txt-validator.dev/static/img/og-image.png?v=fbb16b1b91
layout: provider
modified: '2026-11-17'
name: llms.txt Validator
nav: Providers
network: true
overview: llms.txt Validator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Validator, AI Assistant, SEO, SEO Tools, and Markdown.
random_paper: 12
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 17.9
      score: 21.3
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llms-txt-validator-dev/llms-txt-validator-dev-2026-12-08T225041.png
security:
- kind: domain-security
  name: llms.txt Validator Domain Security
  slug: llms-txt-validator-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: llms.txt Validator Vulnerability Disclosure
  slug: llms-txt-validator-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: llms-txt-validator-dev
tags:
- Validator
- AI Assistant
- SEO
- SEO Tools
- Markdown
- Link Checker
website: https://llms-txt-validator.dev/
---
