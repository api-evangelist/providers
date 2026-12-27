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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Reduck Managed Chrome Playground REST API
  name: Reduck REST API
  slug: reduck-rest-api
- baseURL: https://mcp.reduck.ai
  baseurl_source: declared
  description: 'Reduck API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Reduck API
  slug: reduck-ai-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/reduck-ai/plans/reduck-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reduck-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reduck-ai/rules/reduck-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/reduck-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/reduck-ai/json-ld/reduck-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reduck-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/reduck-ai/vocabulary/reduck-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reduck-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reduck-ai/data-model/reduck-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reduck-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/reduck-ai/cli/reduck-ai-cli.yml
  title: ''
  type: CLI
  url: cli/reduck-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.reduck.ai/
- group: auth
  href: https://artifacts.apis.io/reduck-ai/security/reduck-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/reduck-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/reduck-ai/conformance/reduck-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reduck-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reduck-ai/llms/reduck-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reduck-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/reduck-ai/well-known/reduck-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reduck-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/reduck-ai/well-known/reduck-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reduck-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/reduck-ai/hosts/reduck-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reduck-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reduck-ai/vendors/reduck-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reduck-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reduck.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reduck.ai/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://reduck.ai/explore/scripts/reduck/postman.com/whoami
- group: start
  title: ''
  type: Login
  url: https://reduck.ai/explore/scripts/reduck/claude.ai/login
- group: company
  title: ''
  type: Blog
  url: https://blog.reduck.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reduck.ai/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reduck.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reduck.ai/api-reference/
- group: auth
  href: https://artifacts.apis.io/reduck-ai/security/reduck-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reduck-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reduck-ai/security/reduck-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reduck-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reduck-ai/security/reduck-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reduck-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reduck.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://reduck.ai/pricing
coverage:
  checked: '2026-11-23'
  detail: Docs page https://docs.reduck.ai/api-reference/ returns HTML but provides no OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://docs.reduck.ai/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Reduck provides a Managed Chrome Playground (MCP) that lets users automate web browsers with reusable, typed scripts. It supports Windows, macOS, and Linux, and integrates with AI agents, CLIs, or any HTTP client. Users can run scripts in their own logged‑in Chrome or a Reduck‑managed browser, enabling automation of sites that lack APIs or have limited ones. Pricing includes a free Starter tier, a $20 Pro plan, and a $100 Max plan.
image: https://cdn.reduck.ai/og-image.png
json_schemas:
- name: PostRunRequest
  property_count: 2
  slug: reduck-ai-post-run-request
jsonld:
- class_count: 1
  name: Reduck Ai Context
  property_count: 2
  slug: reduck-ai-context
layout: provider
modified: '2026-11-22'
name: Reduck
nav: Providers
network: true
overview: 'Reduck is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Browser Automation, Browser Scripts, No-Code Automation, and Software-as-a-Service.


  The Reduck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reduck''s developer surface includes CLI, engineering blog, getting-started guide, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: Reduck Plans Pricing
  plan_count: 4
  slug: reduck-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Reduck API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: reduck-ai-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 40.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 42.8
  provenance:
    conformance: derived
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
security:
- kind: domain-security
  name: Reduck Domain Security
  slug: reduck-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Reduck Vulnerability Disclosure
  slug: reduck-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Reduck Trust Center
  slug: reduck-ai-trust-center
  summary_line: SOC 2, GDPR
slug: reduck-ai
tags:
- AI Agents
- Browser Automation
- Browser Scripts
- No-Code Automation
- Software-as-a-Service
website: https://reduck.ai/
---
