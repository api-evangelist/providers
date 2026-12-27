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
  href: https://artifacts.apis.io/manex-ai/security/manex-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/manex-ai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/manex-ai/conformance/manex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manex-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/manex-ai/conformance/manex-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/manex-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/manex-ai/security/manex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manex.ai/en
- group: company
  title: ''
  type: Blog
  url: https://manex.ai/en/blog
- group: operate
  title: ''
  type: Support
  url: https://manex.ai/en/faq
- group: company
  title: ''
  type: About
  url: https://manex.ai/en/company/mission
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manex.ai/en/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manex-ai
- group: agent
  href: https://artifacts.apis.io/manex-ai/llms/manex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manex-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/manex-ai/privacy/manex-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/manex-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/manex-ai/compliance/manex-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/manex-ai-compliance.yml
created: '2026-07-17'
description: 'Manex AI (Manex AI GmbH) is a European enterprise AI company that builds Kosmos, an Autonomous Enterprise AI Platform for industrial and manufacturing OEMs and their suppliers. Kosmos models the domains a business runs on and lets AI agents, workflows, and applications act on full enterprise context instead of fragments. On top of Kosmos, Manex ships purpose-built autonomous suites: Blackbelt (computer-aided quality / CAQ), Takt (manufacturing execution / MES), and Gemba (shopfloor operations), plus Horizon, a distribution platform that makes a solution built at one site instantly available to every other. Manex serves aerospace, automotive, chemistry, electronics, semiconductors, pharma and biotech, heavy equipment, industrial machinery, and home-appliance manufacturers. Made in Europe and built for the strictest compliance standards, the platform runs in cloud, on-premise, or hybrid environments with customer-controlled data residency, GDPR options, ISO 27001 and TISAX certification,
  enterprise access control, and full audit history. Manex AI is a portfolio company of Lightspeed Venture Partners.'
image: https://manex.ai/en/opengraph-image
layout: provider
modified: '2026-07-20'
name: Manex AI
nav: Providers
network: true
overview: 'Manex AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Manufacturing, Industrial, and Enterprise AI.


  Manex AI''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manex-ai/manex-ai-2026-07-25T230032.png
security:
- kind: domain-security
  name: Manex AI Domain Security
  slug: manex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Manex AI Trust Center
  slug: manex-ai-trust-center
  summary_line: ISO 27001, TISAX, GDPR
slug: manex-ai
tags:
- Company
- Artificial Intelligence
- Manufacturing
- Industrial
- Enterprise AI
- Autonomous Agents
- Quality
- Manufacturing Execution
- Compliance
website: https://manex.ai/en
---
