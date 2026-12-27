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
  href: https://artifacts.apis.io/geordie/security/geordie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/geordie-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.geordie.ai/
- group: auth
  href: https://artifacts.apis.io/geordie/security/geordie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geordie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geordie.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geordie.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.geordie.ai/resources
- group: operate
  title: ''
  type: StatusPage
  url: https://status.geordie.ai/
- group: start
  title: ''
  type: Login
  url: https://app.eu.geordie.ai/instance
- group: start
  title: ''
  type: SignUp
  url: https://www.geordie.ai/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geordie.ai/legals/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geordie.ai/legals/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/geordie/terms/geordie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/geordie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/geordie/privacy/geordie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geordie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/geordie/eligibility/geordie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/geordie-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/geordie/data-license/geordie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/geordie-data-license.yml
created: '2026-07-17'
description: Geordie AI is an enterprise AI governance platform that gives organizations visibility into and control over the autonomous AI agents deployed across their environments. It discovers agents across code, cloud, endpoints, and SaaS; maps each agent's posture (permissions, tools, MCP connections, and system prompts); provides behavioral observability with continuous audit trails and anomaly detection; delivers risk intelligence mapped to standards such as OWASP, NIST, ISO 42001, and the EU AI Act; and offers Beam, a real-time remediation layer that applies deterministic controls at the agent level. Geordie raised a $30M Series A and is used by enterprises including Xapo Bank, Fitch Group, Synthesia, AlphaSense, Owkin, OakNorth, and A+E Global Media. The company is SOC 2, ISO/IEC 27001:2022, and GDPR compliant. This profile was surfaced as a portfolio company of Balderton Capital and General Catalyst and enriched by the API Evangelist pipeline; Geordie publishes no public developer
  API.
image: https://www.geordie.ai/images/geordie-og-image.png
layout: provider
modified: '2026-07-19'
name: Geordie AI
nav: Providers
network: true
overview: 'Geordie AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Governance, AI Agents, AI Security, and Observability.


  Geordie AI''s developer surface includes documentation, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geordie/geordie-2026-07-25T215659.png
security:
- kind: domain-security
  name: Geordie AI Domain Security
  slug: geordie-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Geordie AI Trust Center
  slug: geordie-trust-center
  summary_line: SOC 2 Type II, SOC 3, ISO/IEC 27001:2022, GDPR
slug: geordie
tags:
- Company
- AI Governance
- AI Agents
- AI Security
- Observability
- Compliance
- Enterprise Security
- MCP
website: https://www.geordie.ai/
---
