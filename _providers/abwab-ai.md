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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Versioned REST API for MSME credit assessment and decisioning. Submits applications for real-time scoring and returns a decision, risk flags, and pricing (e.g. POST /v1/assessments). Supports webhook '
  name: Abwab.ai Credit Intelligence API
  slug: abwabai-credit-intelligence-api
artifact_total: 3
asyncapis:
- description: ''
  name: Abwab Ai Webhooks
  slug: abwab-ai-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/abwab-ai/security/abwab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abwab-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abwab.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://abwab.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://abwab.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://abwab.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://abwab.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://abwab.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abwab.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abwab.ai/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://abwab.ai/platform/compliance
- group: design
  href: https://artifacts.apis.io/abwab-ai/conformance/abwab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abwab-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/abwab-ai/lifecycle/abwab-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abwab-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/abwab-ai/llms/abwab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abwab-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/abwab-ai/terms/abwab-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abwab-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abwab-ai/privacy/abwab-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abwab-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abwab-ai/compliance/abwab-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/abwab-ai-compliance.yml
created: '2026-07-17'
description: Abwab.ai is an AI-powered credit intelligence platform for MSME (micro, small, and medium enterprise) lending, used by banks, NBFIs, fintechs, funds, and digital platforms to originate loans, assess credit risk, price, and monitor MSME loan portfolios across the full lending lifecycle. The platform combines rules and AI models for real-time credit decisioning, agentic credit intelligence that surfaces leads and flags portfolio risk, and embedded financing for existing SME platforms. It is API-first, plugging into existing loan-origination and core-banking systems without core replacement, with a versioned REST API (api.abwab.ai), webhook notifications, and Python/Node.js SDKs in development. Abwab is focused on the Saudi Arabian market with in-Kingdom data residency and alignment to the SAMA Cybersecurity Framework, PDPL, and Sharia-compliant lending (used by Kafalah). Backed by Speedinvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abwab-ai.png
layout: provider
modified: '2026-07-17'
name: Abwab Ai
nav: Providers
network: true
overview: 'Abwab Ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MSME Lending, Credit Intelligence, Credit Decisioning, and Credit Scoring.


  The Abwab Ai catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Abwab Ai''s developer surface includes documentation, API reference, engineering blog, support, and 12 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 33.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 34.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abwab-ai/abwab-ai-2026-07-25T181413.png
security:
- kind: domain-security
  name: Abwab Ai Domain Security
  slug: abwab-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abwab-ai
tags:
- Company
- MSME Lending
- Credit Intelligence
- Credit Decisioning
- Credit Scoring
- Fintech
- Embedded Finance
- Lending
- Saudi Arabia
- Artificial Intelligence
website: https://abwab.ai
---
