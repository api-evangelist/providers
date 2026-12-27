---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  trial: true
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.zotgpt.uci.edu/v1
  baseurl_source: declared
  description: Vector embeddings across the campus model catalog.
  name: ZotGPT (UC Irvine) Embeddings API
  slug: zotgpt-embeddings-api
- baseURL: https://api.zotgpt.uci.edu/v1
  baseurl_source: declared
  description: Chat completions across the campus model catalog.
  name: ZotGPT (UC Irvine) Chat Completions API
  slug: zotgpt-chat-completions-api
artifact_total: 11
collections:
- collection_type: open
  name: ZotGPT API (Deprecated)
  slug: open-zotgpt-api
- collection_type: open
  name: ZotGPT Gateway
  slug: open-zotgpt-gateway
common:
- group: company
  title: ''
  type: Website
  url: https://zotgpt.uci.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.azureapi.zotgpt.uci.edu
- group: docs
  title: ''
  type: Documentation
  url: https://zotgpt.uci.edu/services/
- group: docs
  title: ''
  type: APIReference
  url: https://zotgpt.uci.edu/services/gateway/
- group: start
  title: ''
  type: GettingStarted
  url: https://zotgpt.uci.edu/services/gateway/clients/
- group: operate
  title: ''
  type: Support
  url: https://zotgpt.uci.edu/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zotgpt.uci.edu/privacy/
- group: other
  title: ''
  type: Organization
  url: https://oit.uci.edu
- group: other
  title: ''
  type: Team
  url: https://zotgpt.uci.edu/team/
- group: company
  title: ''
  type: Partners
  url: https://zotgpt.uci.edu/partners/
- group: other
  title: ''
  type: Sustainability
  url: https://zotgpt.uci.edu/sustainability/
- group: learn
  title: ''
  type: Training
  url: https://zotgpt.uci.edu/services/academy/
- group: other
  title: ''
  type: Prompts
  url: https://zotgpt.uci.edu/prompts/
- group: other
  title: ''
  type: Marketplace
  url: https://zotgpt.uci.edu/services/marketplace/
- group: company
  title: ''
  type: Blog
  url: https://www.oit.uci.edu/services/ai/
- group: auth
  href: https://artifacts.apis.io/zotgpt/authentication/zotgpt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zotgpt-authentication.yml
- group: design
  href: https://artifacts.apis.io/zotgpt/conventions/zotgpt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zotgpt-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/zotgpt/plans/zotgpt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zotgpt-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://zotgpt.uci.edu/services/gateway/
- group: operate
  href: https://artifacts.apis.io/zotgpt/rate-limits/zotgpt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zotgpt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zotgpt/finops/zotgpt-finops.yml
  title: ''
  type: FinOps
  url: finops/zotgpt-finops.yml
- group: design
  href: https://artifacts.apis.io/zotgpt/lifecycle/zotgpt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zotgpt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zotgpt/lifecycle/zotgpt-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zotgpt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zotgpt/changelog/zotgpt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zotgpt-changelog.yml
- group: build
  href: https://artifacts.apis.io/zotgpt/packages/zotgpt-packages.yml
  title: ''
  type: Packages
  url: packages/zotgpt-packages.yml
- group: build
  href: https://artifacts.apis.io/zotgpt/packages/zotgpt-packages.yml
  title: ''
  type: SDKs
  url: packages/zotgpt-packages.yml
- group: build
  href: https://artifacts.apis.io/zotgpt/examples/zotgpt-gateway-examples.yml
  title: ''
  type: Examples
  url: examples/zotgpt-gateway-examples.yml
- group: agent
  href: https://artifacts.apis.io/zotgpt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zotgpt/conformance/zotgpt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zotgpt-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zotgpt/conformance/zotgpt-conformance.yml
  title: ''
  type: Compliance
  url: conformance/zotgpt-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zotgpt/security/zotgpt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zotgpt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zotgpt/well-known/zotgpt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zotgpt-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zotgpt/llms/zotgpt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zotgpt-llms.txt
- group: other
  href: https://artifacts.apis.io/zotgpt/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/zotgpt/privacy/zotgpt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zotgpt-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/zotgpt/deprecation/zotgpt-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/zotgpt-deprecation-policy.yml
created: '2026-07-28'
description: 'ZotGPT is the University of California, Irvine''s institutionally-operated generative AI platform, built and run in-house by the UCI Office of Information Technology AI Team rather than purchased as a vendor seat. Launched to faculty and staff in early 2024 and to students in April 2024, it now spans four end-user products (Chat, ClassChat, Creator, Prompt Library), a training arm (Academy), and two generations of developer API. The platform is deliberately multi-cloud and multi-model: the interactive applications run on UC Irvine''s own AWS accounts in us-west-2 behind Shibboleth SSO, the first-generation developer API was fronted by Azure API Management, and models are sourced across OpenAI, Anthropic (via AWS Bedrock), Google, Azure, and open-source options such as Mistral and DeepSeek. The deprecated Azure-managed API at api.zotgpt.uci.edu is being retired in favor of the ZotGPT Gateway, a Portkey-specification unified AI gateway that gives the campus one endpoint, virtual
  API keys, per-key spend limits, and provider-agnostic model routing. Data is held under UC Irvine''s P3 protection standard, retained 12 months, and contractually excluded from vendor model training.'
finops:
- has_sources: true
  method: searched
  name: ZotGPT (UC Irvine) Finops
  primary_unit: ''
  service_category: ''
  slug: zotgpt-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zotgpt.png
layout: provider
modified: '2026-09-16'
name: ZotGPT (UC Irvine)
nav: Providers
network: true
overview: 'ZotGPT (UC Irvine) publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Embeddings API and Chat Completions API. Tagged areas include Artificial Intelligence, Generative AI, LLM, AI Gateway, and Higher Education.


  The ZotGPT (UC Irvine) catalog on APIs.io includes 1 Spectral governance ruleset.


  ZotGPT (UC Irvine)''s developer surface includes documentation, API reference, getting-started guide, support, training material, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: ZotGPT (UC Irvine) Plans Pricing
  plan_count: 5
  slug: zotgpt-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 6
  name: ZotGPT (UC Irvine) Rate Limits
  slug: zotgpt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ZotGPT (UC Irvine) API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: zotgpt-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 18.4
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.92
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 13.6
    contract_quality: 20.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 43.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zotgpt/zotgpt-2026-08-17T083120.png
security:
- kind: authentication
  name: ZotGPT (UC Irvine) Authentication
  slug: zotgpt-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ZotGPT (UC Irvine) Domain Security
  slug: zotgpt-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: zotgpt-gateway
  slug: zotgpt-gateway
  url: https://artifacts.apis.io/zotgpt/skills/zotgpt-gateway.md
slug: zotgpt
tags:
- Artificial Intelligence
- Generative AI
- LLM
- AI Gateway
- Higher Education
- University
- Education
- Multi-Cloud
- Multi-Model
- Chat Completions
- Embeddings
- Model Routing
- RAG
- Identity
- United States
- California
- Identity Federation
website: https://zotgpt.uci.edu/
---
