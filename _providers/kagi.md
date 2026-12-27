---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kagi Agentic Access
  operation_count: 3
  slug: kagi-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: The Kagi Search API delivers premium, ad-free web search results powered by the Kagi index, designed for AI agents, research workflows, and applications that demand high-quality results.
  name: Kagi Search API
  slug: search-api
- description: The Kagi Enrichment API provides access to Kagi's Teclis non-commercial web index and TinyGem news index for specialized retrieval and discovery workloads.
  name: Kagi Enrichment API
  slug: enrichment-api
- description: The Universal Summarizer API condenses URLs, documents, audio, and video into structured summaries using Kagi's hosted models.
  name: Kagi Universal Summarizer API
  slug: summarizer-api
- description: FastGPT is Kagi's LLM-powered question answering API that combines a hosted model with live Kagi web search for grounded, cited answers.
  name: Kagi FastGPT API
  slug: fastgpt-api
- baseURL: https://kagi.com/api/v0
  baseurl_source: declared
  description: Extract markdown content from web URLs.
  name: Kagi Extract API
  phrasing_intents:
  - id: extract
    intent: Extract clean markdown from URLs
    question: How do I pull clean markdown out of web pages with Kagi?
  phrasing_ops: 1
  slug: kagi-extract-api
- baseURL: https://kagi.com/api/v0
  baseurl_source: declared
  description: Perform Kagi web searches.
  name: Kagi Search API
  phrasing_intents:
  - id: search
    intent: Search the web with a POST request
    question: Can I send a Kagi search query in a JSON body?
  - id: searchGet
    intent: Search the web with a GET request
    question: Can I send a Kagi web search query as a URL parameter?
  phrasing_ops: 2
  slug: kagi-search-api
artifact_total: 17
collections:
- collection_type: open
  name: Kagi Search Extract API
  slug: open-kagi-extract-api
- collection_type: open
  name: Kagi Extract Search API
  slug: open-kagi-search-api
- collection_type: open
  name: Kagi Search API
  slug: open-kagi
common:
- group: other
  href: https://artifacts.apis.io/kagi/capabilities/kagi-capability-edges.yml
  title: Kagi Business Capability Map
  type: CapabilityMap
  url: capabilities/kagi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/kagi/plans/kagi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kagi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kagi/rate-limits/kagi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kagi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kagi/finops/kagi-finops.yml
  title: ''
  type: FinOps
  url: finops/kagi-finops.yml
- group: agent
  href: https://artifacts.apis.io/kagi/agentic-access/kagi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kagi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kagi/security/kagi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kagi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kagi/security/kagi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kagi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kagi/authentication/kagi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kagi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://kagi.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.kagi.com/kagi/api/overview.html
- group: company
  title: ''
  type: Blog
  url: https://blog.kagi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kagisearch
- group: commercial
  title: ''
  type: Pricing
  url: https://help.kagi.com/kagi/api/overview.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kagi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kagi.com/privacy
- group: operate
  title: ''
  type: Discord
  url: https://kagi.com/discord
- group: other
  title: ''
  type: X
  url: https://x.com/kagihq
- group: operate
  title: ''
  type: ChangeLog
  url: https://kagi.com/changelog
- group: other
  href: https://artifacts.apis.io/kagi/privacy/kagi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kagi-privacy-policy.yml
created: '2026-05-23'
description: Kagi is a privacy-focused premium search engine that also operates a commercial APIs portfolio for developers. The Kagi APIs Portal exposes Search, Enrichment, Universal Summarizer, and FastGPT endpoints, plus a free Small Web RSS feed for non-commercial use. The portal includes an API Playground, usage dashboard, and API key management with IP allowlists and per-product scopes. Kagi publishes an OpenAPI specification and ships official client libraries in Python, Go, Rust, and TypeScript. Billing is pay-per-use with monthly invoicing and a Discord community for developer support.
finops:
- has_sources: false
  method: generated
  name: Kagi Finops
  primary_unit: ''
  service_category: API
  slug: kagi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kagi.png
layout: provider
modified: '2026-05-23'
name: Kagi
nav: Providers
network: true
overview: 'Kagi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Extract API, Search API, and 4 more. Tagged areas include Search, Premium Search, AI Search, Summarization, and FastGPT.


  The Kagi catalog on APIs.io includes 1 Spectral governance ruleset.


  Kagi''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 14 more developer resources.'
plans:
- name: Kagi Plans Pricing
  plan_count: 1
  slug: kagi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Kagi Rate Limits
  slug: kagi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Kagi API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: kagi-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 61.5
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kagi/kagi-2026-06-20T183852.png
security:
- kind: authentication
  name: Kagi Authentication
  slug: kagi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kagi Domain Security
  slug: kagi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kagi Vulnerability Disclosure
  slug: kagi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kagi
tags:
- Search
- Premium Search
- AI Search
- Summarization
- FastGPT
- Data Enrichment
- OpenAPI
- Pay-per-use
- Privacy
- LLM
- Web Index
website: https://kagi.com
---
