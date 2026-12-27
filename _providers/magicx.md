---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Framework-agnostic HTTP API behind the AI Autocomplete SDKs. A single POST /api/suggest endpoint drives keystroke-by-keystroke guided autocomplete over a placeholder-based query model, with a POST /ap
  name: AI Autocomplete API
  slug: ai-autocomplete-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/magicx/plans/magicx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magicx-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://magicx.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ai-autocomplete.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ai-autocomplete.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ai-autocomplete.com/docs/http/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://ai-autocomplete.com/docs/http/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://ai-autocomplete.com/other/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://ai-autocomplete.com/other/faqs
- group: start
  title: ''
  type: Login
  url: https://ai-autocomplete.com/account/keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-autocomplete.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-autocomplete.com/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://ai-autocomplete.com/other/enterprise
- group: agent
  href: https://artifacts.apis.io/magicx/llms/magicx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicx-llms.txt
- group: build
  href: https://artifacts.apis.io/magicx/packages/magicx-packages.yml
  title: ''
  type: Packages
  url: packages/magicx-packages.yml
- group: build
  href: https://artifacts.apis.io/magicx/packages/magicx-packages.yml
  title: ''
  type: SDKs
  url: packages/magicx-packages.yml
- group: auth
  href: https://artifacts.apis.io/magicx/authentication/magicx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magicx-authentication.yml
- group: design
  href: https://artifacts.apis.io/magicx/conventions/magicx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magicx-conventions.yml
- group: design
  href: https://artifacts.apis.io/magicx/errors/magicx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magicx-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/magicx/mcp/magicx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/magicx-mcp.yml
- group: design
  href: https://artifacts.apis.io/magicx/conformance/magicx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magicx-conformance.yml
- group: auth
  href: https://artifacts.apis.io/magicx/security/magicx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/magicx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/magicx/terms/magicx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/magicx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/magicx/privacy/magicx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/magicx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/magicx/eligibility/magicx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/magicx-eligibility.yml
created: '2026-07-17'
description: MagicX Inc. builds software that lets people take actions instantly from any text box. Its flagship developer product, AI Autocomplete, is a drop-in SDK and HTTP API that turns a blank input into instant intent — guiding users on what to type with roughly 200ms suggestions, delivered as native SDKs for React, Angular, Vanilla JS and Swift or a framework-agnostic HTTP API. Auth uses public, secret, and short-lived access-token keys, and pricing is usage-based per prediction with a SOC 2 enterprise tier. MagicX also ships Hero Assistant, a consumer AI assistant. The company is backed by Forerunner Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/magicx.png
layout: provider
modified: '2026-07-20'
name: MagicX
nav: Providers
network: true
overview: 'MagicX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Autocomplete, Developer Tools, and SDK.


  MagicX''s developer surface includes documentation, API reference, getting-started guide, pricing, authentication, and 20 more developer resources.'
plans:
- name: MagicX Plans Pricing
  plan_count: 2
  slug: magicx-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 37.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 38.2
  provenance:
    conformance: first-party
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magicx/magicx-2026-07-25T225856.png
security:
- kind: authentication
  name: MagicX Authentication
  slug: magicx-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: MagicX Domain Security
  slug: magicx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magicx
tags:
- Company
- Artificial Intelligence
- Autocomplete
- Developer Tools
- SDK
- Natural-Language
- Productivity
- Machine Learning
website: https://magicx.ai
---
