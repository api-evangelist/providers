---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP endpoint providing AI visibility scoring tools for domain visibility, industry summary, and methodology.
  name: AI Visibility Index MCP Server
  slug: ai-visibility-index-dev-mcp-server
- description: 'AI Visibility Index API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: AI Visibility Index API
  slug: ai-visibility-index-dev-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/ai-visibility-index-dev/capabilities/ai-visibility-index-dev-capability-edges.yml
  title: AI Visibility Index Business Capability Map
  type: CapabilityMap
  url: capabilities/ai-visibility-index-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ai-visibility-index-dev/plans/ai-visibility-index-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-visibility-index-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ai-visibility-index-dev/rules/ai-visibility-index-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/ai-visibility-index-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/ai-visibility-index-dev/vocabulary/ai-visibility-index-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ai-visibility-index-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ai-visibility-index-dev/conformance/ai-visibility-index-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-visibility-index-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ai-visibility-index-dev/llms/ai-visibility-index-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-visibility-index-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/ai-visibility-index-dev/mcp/ai-visibility-index-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ai-visibility-index-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ai-visibility-index-dev/hosts/ai-visibility-index-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-visibility-index-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-visibility-index-dev/vendors/ai-visibility-index-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-visibility-index-dev-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://ai-visibility-index.dev/docs/mcp/
- group: auth
  href: https://artifacts.apis.io/ai-visibility-index-dev/security/ai-visibility-index-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-visibility-index-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-visibility-index.dev/
- group: company
  title: ''
  type: Blog
  url: https://ai-visibility-index.dev/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://ai-visibility-index.dev/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-visibility-index.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-visibility-index.dev/privacy/
- group: operate
  title: ''
  type: Support
  url: https://ai-visibility-index.dev/contact/
- group: commercial
  href: https://artifacts.apis.io/ai-visibility-index-dev/terms/ai-visibility-index-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-visibility-index-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-visibility-index-dev/privacy/ai-visibility-index-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-visibility-index-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-visibility-index-dev/eligibility/ai-visibility-index-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-visibility-index-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-visibility-index-dev/ai-preferences/ai-visibility-index-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-visibility-index-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai-visibility-index-dev/data-license/ai-visibility-index-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-visibility-index-dev-data-license.yml
created: '2026-11-01'
description: ChatGPT・Claude・Gemini・Perplexityで調査したEC104社のAI可視性スコアとランキングを無料公開。対象外ドメインは、4エンジンの新規測定・競合比較・改善提案を含む個別診断を選べます。 公開ランキング対象のEC104社について、ChatGPT・Claude・Gemini・Perplexityの保存済みスコアと順位を確認できます。対象外ドメインは、個別診断で新規測定・競合比較・改善提案まで受け付けています。
image: https://ai-visibility-index.dev/images/ogp-default.png
layout: provider
mcp_servers:
- description: ''
  name: AI Visibility Index MCP endpoint (Streamable HTTP)
  slug: ai-visibility-index-mcp-endpoint-streamable-http
modified: '2026-11-01'
name: AI Visibility Index
nav: Providers
network: true
overview: 'AI Visibility Index is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visibility, Index, Rankings, and EC104.


  The AI Visibility Index catalog on APIs.io includes 1 Spectral governance ruleset.


  AI Visibility Index''s developer surface includes getting-started guide, engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: AI Visibility Index Plans Pricing
  plan_count: 1
  slug: ai-visibility-index-dev-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: AI Visibility Index API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: ai-visibility-index-dev-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 27.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.22
  coverage:
    artifact_dirs: 33
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-visibility-index-dev/ai-visibility-index-dev-2026-12-08T092027.png
security:
- kind: authentication
  name: AI Visibility Index Authentication
  slug: ai-visibility-index-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AI Visibility Index Domain Security
  slug: ai-visibility-index-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ai-visibility-index-dev
tags:
- Artificial Intelligence
- Visibility
- Index
- Rankings
- EC104
website: https://ai-visibility-index.dev/
---
