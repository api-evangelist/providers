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
  href: https://artifacts.apis.io/reindeer-ai/security/reindeer-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reindeer-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reindeer-ai/security/reindeer-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/reindeer-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reindeer-ai/security/reindeer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reindeer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reindeer.ai
- group: company
  title: ''
  type: Blog
  url: https://reindeer.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://reindeer.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reindeer.ai/legal/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://reindeer.ai/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reindeer-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Reindeer_AI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@reindeer_ai_official
- group: other
  href: https://artifacts.apis.io/reindeer-ai/privacy/reindeer-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reindeer-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reindeer-ai/compliance/reindeer-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reindeer-ai-compliance.yml
created: '2026-07-17'
description: Reindeer AI is an enterprise agentic AI platform that automates back-office business operations across finance, banking, insurance, supply chain, procurement, legal compliance, and global business services. Founded in 2024 with offices in New York and Tel Aviv, Reindeer deploys custom AI agents that learn from operational workflows using its Fast Track Training approach (functional models in roughly two weeks from a small number of samples), with human-in-the-loop escalation, continuous learning, and Model Reality Grounding safeguards against hallucination. It ships 200+ pre-trained skills and 200+ out-of-the-box integrations into systems such as SAP, Oracle, NetSuite, Workday, ServiceNow, and Salesforce, is model-agnostic (Claude, GPT, Gemini, Bedrock, DeepSeek, GLM), and emphasizes customer data ownership and enterprise security (ISO 27001, SOC 2 Type 2, GDPR, HIPAA, CCPA). Reindeer is backed by Lightspeed Venture Partners, TEAM8, and Vesey Ventures. Reindeer does not publish
  a public developer API, OpenAPI, SDKs, or a developer portal; the product is delivered as an enterprise engagement, so this profile captures company identity and security posture rather than an API surface.
image: https://cdn.prod.website-files.com/68aadc26bd9a46b617d5d6da/69e5cb9c638a9ddb5112b3dd_raindeer-logo-white.avif
layout: provider
modified: '2026-07-21'
name: Reindeer AI
nav: Providers
network: true
overview: 'Reindeer AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Enterprise Automation, and Supply Chain.


  Reindeer AI''s developer surface includes engineering blog, support, YouTube channel, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reindeer-ai/reindeer-ai-2026-09-02T153256.png
security:
- kind: domain-security
  name: Reindeer AI Domain Security
  slug: reindeer-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Reindeer AI Trust Center
  slug: reindeer-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: reindeer-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Enterprise Automation
- Supply Chain
- Finance
- Procurement
- Back Office
website: https://reindeer.ai
---
