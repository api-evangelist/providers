---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    consent_identity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the AI model website at www.ai-model.jp: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs'
  name: AI model Website (WordPress REST)
  slug: ai-model-jp-website-wordpress-rest
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.ai-model.jp/
- group: company
  title: ''
  type: Blog
  url: https://www.ai-model.jp/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ai-model.jp/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.ai-model.jp/contact/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.ai-model.jp/wp/wp-content/themes/aimodel/pdfs/ai-model_policy.pdf
- group: auth
  title: ''
  type: InformationSecurityPolicy
  url: https://www.ai-model.jp/wp/wp-content/themes/aimodel/pdfs/security_policy.pdf
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/aimodel/
- group: auth
  href: https://artifacts.apis.io/aimodel/authentication/aimodel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimodel-authentication.yml
- group: design
  href: https://artifacts.apis.io/aimodel/conventions/aimodel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aimodel-conventions.yml
- group: design
  href: https://artifacts.apis.io/aimodel/errors/aimodel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aimodel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aimodel/data-model/aimodel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aimodel-data-model.yml
- group: design
  href: https://artifacts.apis.io/aimodel/lifecycle/aimodel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aimodel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aimodel/conformance/aimodel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aimodel-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aimodel/security/aimodel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimodel-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/aimodel/rate-limits/aimodel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aimodel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aimodel/plans/aimodel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimodel-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/aimodel/packages/aimodel-packages.yml
  title: ''
  type: Packages
  url: packages/aimodel-packages.yml
- group: agent
  href: https://artifacts.apis.io/aimodel/mcp/aimodel-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aimodel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aimodel/llms/aimodel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimodel-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimodel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-09-14'
description: 'AI model株式会社 (AI model Inc.) is a Tokyo generative-AI company, founded in August 2020 and headquartered in the Sumitomo Fudosan Toranomon Tower, Minato-ku, that generates and licenses photorealistic AI models and AI talent for apparel, e-commerce and advertising imagery. Its service replaces conventional model photography for product shots (ささげ), key visuals, lookbooks, television commercials, outdoor advertising and in-store POP, and it co-developed the AI character MirAI with Canon Marketing Japan. Its November 2024 Series A was backed by SBI Investment, NTT Docomo Ventures, the Canon Marketing Japan MIRAI Fund with Global Brain, Mitsukoshi Isetan Innovations, Sazaby League and Mitsubishi UFJ Capital; EquityZen reports a pre-Series B round with SBI Investment and Canon MJ CVC as of January 2026. AI model sells a managed creative service, not software: it publishes no developer portal, no API reference, no pricing page, no SDKs and no terms of service, and api., docs., developer.,
  developers. and app. under ai-model.jp do not resolve. The one public, anonymous, machine-readable surface on its estate is the WordPress REST API behind www.ai-model.jp, which serves its published AI model roster (8 records), company news (39), pages, the media library and site-wide search - captured here as three derived OpenAPI documents.'
image: https://www.ai-model.jp/wp/wp-content/uploads/2022/03/MV.jpg
layout: provider
modified: '2026-09-14'
name: AI model
nav: Providers
network: true
overview: 'AI model publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Website (WordPress REST). Tagged areas include Artificial Intelligence, Generative AI, Japan, E-Commerce, and Fashion.


  The AI model catalog on APIs.io includes 1 Spectral governance ruleset.


  AI model''s developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: AI model Plans Pricing
  plan_count: 0
  slug: aimodel-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: AI model Rate Limits
  slug: aimodel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AI model API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: aimodel-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 17.9
      score: 10.8
      weight: 0.15
    base: 23.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.27
  coverage:
    artifact_dirs: 22
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 28.6
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 22.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aimodel/aimodel-2026-10-11T093426.png
security:
- kind: authentication
  name: AI model Authentication
  slug: aimodel-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AI model Domain Security
  slug: aimodel-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: aimodel-browse-ai-model-roster
  slug: aimodel-browse-ai-model-roster
  url: https://artifacts.apis.io/aimodel/skills/aimodel-browse-ai-model-roster.md
- name: aimodel-track-company-news
  slug: aimodel-track-company-news
  url: https://artifacts.apis.io/aimodel/skills/aimodel-track-company-news.md
slug: aimodel
tags:
- Artificial Intelligence
- Generative AI
- Japan
- E-Commerce
- Fashion
- Apparel
- Advertising
- Marketing
- Content
- Digital Human
- Media
- WordPress
website: https://www.ai-model.jp/
---
