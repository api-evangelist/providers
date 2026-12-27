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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.aivar.tech/blog
- group: auth
  href: https://artifacts.apis.io/aivar/security/aivar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivar.tech/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivar.tech/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivar.tech/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://aivar.tech/faqs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aivar-innovations/
- group: commercial
  href: https://artifacts.apis.io/aivar/terms/aivar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aivar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aivar/privacy/aivar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aivar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aivar/eligibility/aivar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aivar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aivar/ai-preferences/aivar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aivar-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aivar.tech/.well-known/agent-skills/index.json
created: '2026-07-17'
description: 'Aivar Innovations is an enterprise AI consulting and development firm that helps regulated and large organizations move agentic AI systems from pilot to scaled production. Alongside strategic AI consulting, custom AI development, managed AI/ML operations, data services, and cloud transformation, Aivar ships three accelerators: Convogent AI (autonomous voice and conversational agents in 16+ languages with sub-500ms latency), Velogent AI (governed agentic process automation for regulated industries), and Kubogent AI (enterprise AI infrastructure on Kubernetes). The company operates a professional-services model and does not currently publish a public, self-service API, SDKs, or developer documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aivar.png
layout: provider
modified: '2026-10-06'
name: Aivar
nav: Providers
network: true
overview: 'Aivar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Consulting, and Voice AI.


  Aivar''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aivar/aivar-2026-07-25T195456.png
security:
- kind: domain-security
  name: Aivar Domain Security
  slug: aivar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aivar
tags:
- Company
- Artificial Intelligence
- AI Agents
- Consulting
- Voice AI
- Process Automation
- Kubernetes
website: https://aivar.tech/
---
