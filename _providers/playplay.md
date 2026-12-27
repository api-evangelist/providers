---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/playplay/rate-limits/playplay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/playplay-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://playplay.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://playplay.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://playplay.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.playplay.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playplay.com/legal-information
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playplay.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/playplay/security/playplay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/playplay-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://playplay.com/security
- group: auth
  title: ''
  type: Security
  url: https://playplay.com/security
- group: auth
  href: https://artifacts.apis.io/playplay/security/playplay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/playplay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/playplay/security/playplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playplay-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://playplay.com/sign-up
- group: commercial
  href: https://artifacts.apis.io/playplay/plans/playplay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playplay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/playplay/lifecycle/playplay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/playplay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/playplay/components/playplay-components.yml
  title: ''
  type: Components
  url: components/playplay-components.yml
- group: agent
  href: https://artifacts.apis.io/playplay/llms/playplay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playplay-llms.txt
- group: commercial
  href: https://artifacts.apis.io/playplay/terms/playplay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/playplay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/playplay/privacy/playplay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/playplay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/playplay/compliance/playplay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/playplay-compliance.yml
- group: other
  href: https://artifacts.apis.io/playplay/eligibility/playplay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/playplay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/playplay/ai-preferences/playplay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/playplay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/playplay/data-license/playplay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/playplay-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: PlayPlay ships no developer program at all — api./developer./developers./docs.playplay.com have no DNS record, /openapi.json 404s on playplay.com, app.playplay.com and design.playplay.com, and all 242 English Help Center articles pulled from the public Zendesk API mention an API zero times; the only integration PlayPlay documents is a copy-paste HTML video embed.
  evidence:
  - status: 404
    url: https://playplay.com/openapi.json
  - status: 404
    url: https://app.playplay.com/openapi.json
  - status: 404
    url: https://app.playplay.com/graphql
  - status: 404
    url: https://playplay.com/.well-known/agent-card.json
  - status: 200
    url: https://playplay-support.zendesk.com/api/v2/help_center/en-us/articles.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: PlayPlay is an online video and visual creation platform that lets business teams produce on-brand videos and images without prior editing experience. Through a drag-and-drop editor, AI-assisted tools (text-to-video, script and voice-over generation, automatic subtitles) and enterprise collaboration, brand-kit and review workflows, it serves marketing, communications and HR teams at large organizations. Founded in France and backed by Balderton Capital, Insight Partners and Point Nine, PlayPlay is a SaaS product without a public developer API; this API Evangelist profile captures its published identity, legal and security surface (ISO 27001, SOC 2, GDPR).
image: https://playplay.com/favicon.ico
layout: provider
modified: '2026-08-13'
name: PlayPlay
nav: Providers
network: true
overview: 'PlayPlay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Video Creation, Content Creation, and Marketing.


  PlayPlay''s developer surface includes pricing, engineering blog, support, signup flow, and 19 more developer resources.'
plans:
- name: PlayPlay Plans Pricing
  plan_count: 2
  slug: playplay-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: PlayPlay Rate Limits
  slug: playplay-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 25.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 26.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/playplay/playplay-2026-09-02T151502.png
security:
- kind: domain-security
  name: PlayPlay Domain Security
  slug: playplay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PlayPlay Vulnerability Disclosure
  slug: playplay-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PlayPlay Trust Center
  slug: playplay-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: playplay
tags:
- Company
- Video
- Video Creation
- Content Creation
- Marketing
- Media
- Software-as-a-Service
- Artificial Intelligence
- No-Code
website: https://playplay.com/
---
