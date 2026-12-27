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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/doczen/security/doczen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doczen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doczen.com
- group: company
  title: ''
  type: Blog
  url: https://www.doczen.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doczen.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doczen.com/eula
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.eu.vanta.com/doczen.com/trust/t4mr1pokciixj4vpiiogvl
- group: auth
  title: ''
  type: Compliance
  url: https://app.eu.vanta.com/doczen.com/trust/t4mr1pokciixj4vpiiogvl
- group: agent
  href: https://artifacts.apis.io/doczen/llms/doczen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doczen-llms.txt
- group: agent
  href: https://artifacts.apis.io/doczen/well-known/doczen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doczen-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/doczen/terms/doczen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doczen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doczen/privacy/doczen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doczen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doczen/compliance/doczen-compliance.yml
  title: ''
  type: Attestations
  url: compliance/doczen-compliance.yml
- group: other
  href: https://artifacts.apis.io/doczen/eligibility/doczen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doczen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doczen/ai-preferences/doczen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doczen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doczen/data-license/doczen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doczen-data-license.yml
created: '2026-07-17'
description: Doczen is an enterprise AI transformation platform that connects business signals to actionable outcomes, helping large organizations adopt AI in days rather than months. The product uses AI agents to interview employees and aggregate signals from communication and productivity tools to surface operational issues, then ranks the resulting opportunities by financial impact, ROI, feasibility, and urgency. It guides implementation through buy-vs-build decisions and vendor recommendations, and runs a continuous monitoring loop that tracks progress and measures business impact. Doczen targets enterprises across financial services, healthcare, manufacturing, energy, technology, and transportation and logistics, and integrates with hundreds of tools. It advertises an enterprise security and compliance posture (ISO 27001, SOC 2, GDPR, EU AI Act) via a Vanta-hosted trust center. Doczen is backed by Seedcamp and was added to the API Evangelist network from the Seedcamp portfolio; it currently
  exposes no public developer API.
image: https://www.doczen.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Doczen
nav: Providers
network: true
overview: 'Doczen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Transformation, Enterprise Software, and Software-as-a-Service.


  Doczen''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doczen/doczen-2026-07-25T212226.png
security:
- kind: domain-security
  name: Doczen Domain Security
  slug: doczen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Doczen Trust Center
  slug: doczen-trust-center
  summary_line: ISO 27001, SOC 2, GDPR, EU AI Act
slug: doczen
tags:
- Company
- Artificial Intelligence
- AI Transformation
- Enterprise Software
- Software-as-a-Service
- AI Agents
- Digital Transformation
- Business Intelligence
website: https://www.doczen.com
---
