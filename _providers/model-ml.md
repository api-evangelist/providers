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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.modelml.com/
- group: company
  title: ''
  type: Blog
  url: https://www.modelml.com/blog
- group: auth
  title: ''
  type: Security
  url: https://www.modelml.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.modelml.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.modelml.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modelml.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modelml.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.modelml.com/contact-us
- group: auth
  href: https://artifacts.apis.io/model-ml/security/model-ml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/model-ml-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/model-ml/terms/model-ml-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/model-ml-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/model-ml/privacy/model-ml-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/model-ml-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/model-ml/compliance/model-ml-compliance.yml
  title: ''
  type: Attestations
  url: compliance/model-ml-compliance.yml
- group: other
  href: https://artifacts.apis.io/model-ml/eligibility/model-ml-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/model-ml-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/model-ml/ai-preferences/model-ml-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/model-ml-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/model-ml/data-license/model-ml-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/model-ml-data-license.yml
created: '2026-07-17'
description: Model ML is an AI-native platform for financial services that embeds an agentic "finance agent" into the tools professionals already use — Excel, PowerPoint, Outlook, its own app, and a firm's internal systems. It automates deliverables through Workflows, runs compound-intelligence analysis via Grids, performs document review and risk assessment, captures information with a Notetaker, and answers questions through Chat and agentic dashboards backed by real-time data connections. It targets investment banking, consulting, private equity and credit, and asset and wealth management. Model ML is a fintech company backed by QED Investors. The company publishes a trust center and a security program (ISO/IEC 27001, SOC 2 Type II, GDPR) but does not currently expose a public developer API, SDK, or API documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/model-ml.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.modelml.com over HTTP.
  name: Model ML MCP Server
  slug: model-ml
modified: '2026-07-20'
name: Model ML
nav: Providers
network: true
overview: 'Model ML is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Artificial Intelligence, Financial Services, and AI Agents.


  Model ML''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 17.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/model-ml/model-ml-2026-08-07T183924.png
security:
- kind: domain-security
  name: Model ML Domain Security
  slug: model-ml-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Model ML Trust Center
  slug: model-ml-trust-center
  summary_line: ISO/IEC 27001, SOC 2 Type II, GDPR
slug: model-ml
tags:
- Company
- Fintech
- Artificial Intelligence
- Financial Services
- AI Agents
- Investment Banking
- Enterprise
- Document Automation
website: https://www.modelml.com/
---
